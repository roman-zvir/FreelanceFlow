import { NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";
import { requireUserId } from "@/lib/session";

type Params = { params: Promise<{ id: string }> };

export async function GET(_req: Request, { params }: Params) {
  const userId = await requireUserId();
  const { id } = await params;

  const client = await prisma.client.findFirst({
    where: { id, userId },
    include: {
      tasks: {
        orderBy: { createdAt: "desc" },
        include: {
          timeEntries: true,
        },
      },
    },
  });

  if (!client) {
    return NextResponse.json({ error: "Not found" }, { status: 404 });
  }
  return NextResponse.json(client);
}
