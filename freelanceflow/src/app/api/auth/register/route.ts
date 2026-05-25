import { NextResponse } from "next/server";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { hashPassword } from "@/lib/password";
import { createSession } from "@/lib/session";

const schema = z.object({
  email: z.string().email(),
  password: z.string().min(6),
  name: z.string().min(1).optional(),
});

export async function POST(req: Request) {
  const body = await req.json();
  const parsed = schema.safeParse(body);
  if (!parsed.success) {
    return NextResponse.json({ error: "Невірні дані" }, { status: 400 });
  }

  const { email, password, name } = parsed.data;
  const exists = await prisma.user.findUnique({ where: { email } });
  if (exists) {
    return NextResponse.json({ error: "Email вже зайнятий" }, { status: 409 });
  }

  const user = await prisma.user.create({
    data: {
      email,
      name: name ?? email.split("@")[0],
      passwordHash: await hashPassword(password),
    },
  });

  await createSession({ userId: user.id, email: user.email });
  return NextResponse.json({ ok: true });
}
