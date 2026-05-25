import { NextResponse } from "next/server";
import { brightnessFromMinutes } from "@/lib/constellation";
import { prisma } from "@/lib/prisma";
import { requireUserId } from "@/lib/session";

function startOfWeek(d: Date) {
  const x = new Date(d);
  const day = x.getDay();
  const diff = day === 0 ? 6 : day - 1;
  x.setHours(0, 0, 0, 0);
  x.setDate(x.getDate() - diff);
  return x;
}

export async function GET() {
  const userId = await requireUserId();
  const weekStart = startOfWeek(new Date());

  const [entries, clients, activeTimer, doneThisWeek] = await Promise.all([
    prisma.timeEntry.findMany({
      where: {
        task: { client: { userId } },
        startedAt: { gte: weekStart },
        durationMinutes: { not: null },
      },
      select: {
        durationMinutes: true,
        task: { select: { clientId: true } },
      },
    }),
    prisma.client.findMany({
      where: { userId },
      include: { _count: { select: { tasks: true } } },
    }),
    prisma.activeTimer.findUnique({
      where: { userId },
      include: {
        task: { include: { client: { select: { name: true, color: true } } } },
      },
    }),
    prisma.task.count({
      where: {
        client: { userId },
        status: "DONE",
        updatedAt: { gte: weekStart },
      },
    }),
  ]);

  const minutesByClient = new Map<string, number>();
  for (const e of entries) {
    const id = e.task.clientId;
    minutesByClient.set(
      id,
      (minutesByClient.get(id) ?? 0) + (e.durationMinutes ?? 0),
    );
  }

  const maxMinutes = Math.max(1, ...minutesByClient.values(), 0);
  const totalMinutes = [...minutesByClient.values()].reduce((a, b) => a + b, 0);

  const stars = clients.map((c) => ({
    id: c.id,
    name: c.name,
    codename: c.tagline,
    color: c.color,
    taskCount: c._count.tasks,
    minutesWeek: minutesByClient.get(c.id) ?? 0,
    brightness: brightnessFromMinutes(
      minutesByClient.get(c.id) ?? 0,
      maxMinutes,
    ),
  }));

  return NextResponse.json({
    focusSessions: entries.length,
    hoursFocused: Math.round((totalMinutes / 60) * 10) / 10,
    contractsClosed: doneThisWeek,
    stars,
    activeMission: activeTimer
      ? {
          task: activeTimer.task.title,
          client: activeTimer.task.client.name,
          color: activeTimer.task.client.color,
        }
      : null,
  });
}
