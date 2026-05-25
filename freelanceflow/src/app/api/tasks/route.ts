import { NextResponse } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireUserId } from "@/lib/session";

const schema = z.object({
  clientId: z.string(),
  title: z.string().min(1),
  description: z.string().optional(),
});

export async function POST(req: Request) {
  const userId = await requireUserId();
  const parsed = schema.safeParse(await req.json());
  if (!parsed.success) {
    return NextResponse.json({ error: "Невірні дані" }, { status: 400 });
  }

  const client = await prisma.client.findFirst({
    where: { id: parsed.data.clientId, userId },
  });
  if (!client) {
    return NextResponse.json({ error: "Клієнт не знайдений" }, { status: 404 });
  }

  const task = await prisma.task.create({
    data: {
      clientId: client.id,
      title: parsed.data.title,
      description: parsed.data.description,
    },
  });
  return NextResponse.json(task);
}
