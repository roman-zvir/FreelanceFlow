import { NextResponse } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { pickClientColor } from "@/lib/flow-score";
import { requireUserId } from "@/lib/session";

export async function GET() {
  const userId = await requireUserId();
  const clients = await prisma.client.findMany({
    where: { userId },
    orderBy: { createdAt: "desc" },
    include: {
      _count: { select: { tasks: true } },
    },
  });
  return NextResponse.json(clients);
}

const createSchema = z.object({
  name: z.string().min(1),
  email: z.string().email().optional().or(z.literal("")),
  tagline: z.string().max(80).optional(),
});

export async function POST(req: Request) {
  const userId = await requireUserId();
  const parsed = createSchema.safeParse(await req.json());
  if (!parsed.success) {
    return NextResponse.json({ error: "Невірні дані" }, { status: 400 });
  }

  const count = await prisma.client.count({ where: { userId } });
  const client = await prisma.client.create({
    data: {
      userId,
      name: parsed.data.name,
      email: parsed.data.email || null,
      tagline: parsed.data.tagline || null,
      color: pickClientColor(count),
    },
  });
  return NextResponse.json(client);
}
