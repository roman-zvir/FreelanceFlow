import { NextResponse } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireUserId } from "@/lib/session";
import { minutesBetween } from "@/lib/time";

export async function GET() {
  const userId = await requireUserId();
  const active = await prisma.activeTimer.findUnique({
    where: { userId },
    include: {
      task: { include: { client: { select: { name: true, color: true } } } },
    },
  });
  return NextResponse.json(active);
}

const startSchema = z.object({ taskId: z.string() });

export async function POST(req: Request) {
  const userId = await requireUserId();
  const parsed = startSchema.safeParse(await req.json());
  if (!parsed.success) {
    return NextResponse.json({ error: "Невірні дані" }, { status: 400 });
  }

  const task = await prisma.task.findFirst({
    where: { id: parsed.data.taskId, client: { userId } },
  });
  if (!task) {
    return NextResponse.json({ error: "Завдання не знайдено" }, { status: 404 });
  }

  const existing = await prisma.activeTimer.findUnique({ where: { userId } });
  if (existing) {
    return NextResponse.json(
      { error: "Спочатку зупиніть поточний таймер" },
      { status: 409 },
    );
  }

  await prisma.$transaction([
    prisma.task.update({
      where: { id: task.id },
      data: { status: "IN_PROGRESS" },
    }),
    prisma.activeTimer.create({
      data: { userId, taskId: task.id },
    }),
  ]);

  return NextResponse.json({ ok: true });
}

export async function DELETE() {
  const userId = await requireUserId();
  const active = await prisma.activeTimer.findUnique({ where: { userId } });
  if (!active) {
    return NextResponse.json({ error: "Таймер не запущено" }, { status: 400 });
  }

  const endedAt = new Date();
  const durationMinutes = minutesBetween(active.startedAt, endedAt);

  await prisma.$transaction([
    prisma.timeEntry.create({
      data: {
        taskId: active.taskId,
        startedAt: active.startedAt,
        endedAt,
        durationMinutes,
      },
    }),
    prisma.activeTimer.delete({ where: { userId } }),
  ]);

  return NextResponse.json({ ok: true, durationMinutes });
}
