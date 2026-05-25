import { NextResponse } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/prisma";

const STATUSES = ["TODO", "IN_PROGRESS", "DONE"] as const;
import { requireUserId } from "@/lib/session";

type Params = { params: Promise<{ id: string }> };

async function getOwnedTask(taskId: string, userId: string) {
  return prisma.task.findFirst({
    where: { id: taskId, client: { userId } },
  });
}

export async function PATCH(req: Request, { params }: Params) {
  const userId = await requireUserId();
  const { id } = await params;
  const task = await getOwnedTask(id, userId);
  if (!task) {
    return NextResponse.json({ error: "Not found" }, { status: 404 });
  }

  const schema = z.object({
    title: z.string().min(1).optional(),
    description: z.string().optional(),
    status: z.enum(STATUSES).optional(),
  });
  const parsed = schema.safeParse(await req.json());
  if (!parsed.success) {
    return NextResponse.json({ error: "Невірні дані" }, { status: 400 });
  }

  const updated = await prisma.task.update({
    where: { id },
    data: parsed.data,
  });
  return NextResponse.json(updated);
}

export async function DELETE(_req: Request, { params }: Params) {
  const userId = await requireUserId();
  const { id } = await params;
  const task = await getOwnedTask(id, userId);
  if (!task) {
    return NextResponse.json({ error: "Not found" }, { status: 404 });
  }
  await prisma.task.delete({ where: { id } });
  return NextResponse.json({ ok: true });
}
