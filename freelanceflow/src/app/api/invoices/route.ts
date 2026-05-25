import { NextResponse } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireUserId } from "@/lib/session";
import { formatHoursDecimal } from "@/lib/time";

export async function GET() {
  const userId = await requireUserId();
  const invoices = await prisma.invoice.findMany({
    where: { userId },
    orderBy: { issuedAt: "desc" },
    include: { client: true },
  });
  return NextResponse.json(invoices);
}

const schema = z.object({
  clientId: z.string(),
  taskIds: z.array(z.string()).min(1),
});

export async function POST(req: Request) {
  const userId = await requireUserId();
  const parsed = schema.safeParse(await req.json());
  if (!parsed.success) {
    return NextResponse.json({ error: "Оберіть завдання" }, { status: 400 });
  }

  const user = await prisma.user.findUniqueOrThrow({ where: { id: userId } });
  const client = await prisma.client.findFirst({
    where: { id: parsed.data.clientId, userId },
  });
  if (!client) {
    return NextResponse.json({ error: "Клієнт не знайдений" }, { status: 404 });
  }

  const tasks = await prisma.task.findMany({
    where: {
      id: { in: parsed.data.taskIds },
      clientId: client.id,
      status: "DONE",
    },
    include: { timeEntries: true },
  });

  if (tasks.length === 0) {
    return NextResponse.json(
      { error: "Немає завершених завдань з обраними ID" },
      { status: 400 },
    );
  }

  const lines = tasks.map((t) => {
    const minutes = t.timeEntries.reduce(
      (sum, e) => sum + (e.durationMinutes ?? 0),
      0,
    );
    const hours = formatHoursDecimal(minutes);
    return {
      taskId: t.id,
      title: t.title,
      hours,
      amount: hours * user.hourlyRate,
    };
  });

  const totalHours = lines.reduce((s, l) => s + l.hours, 0);
  const totalAmount = lines.reduce((s, l) => s + l.amount, 0);

  const count = await prisma.invoice.count({ where: { userId } });
  const number = `FF-${new Date().getFullYear()}-${String(count + 1).padStart(4, "0")}`;

  const invoice = await prisma.invoice.create({
    data: {
      number,
      userId,
      clientId: client.id,
      hourlyRate: user.hourlyRate,
      totalHours,
      totalAmount,
      lineItems: JSON.stringify(lines),
    },
    include: { client: true },
  });

  return NextResponse.json(invoice);
}
