import { PrismaClient } from "@prisma/client";
import { hashPassword } from "../src/lib/password";
import { pickClientColor } from "../src/lib/flow-score";

const prisma = new PrismaClient();

async function main() {
  const email = "demo@freelanceflow.local";
  await prisma.user.deleteMany({ where: { email } });

  const user = await prisma.user.create({
    data: {
      email,
      name: "Роман Звір",
      passwordHash: await hashPassword("demo123"),
      hourlyRate: 850,
    },
  });

  const c1 = await prisma.client.create({
    data: {
      userId: user.id,
      name: "NovaTech Studio",
      tagline: "Операція «Орбіта»",
      color: pickClientColor(0),
    },
  });

  const t1 = await prisma.task.create({
    data: { clientId: c1.id, title: "Аудит UX поточного інтерфейсу", status: "DONE" },
  });
  await prisma.timeEntry.create({
    data: {
      taskId: t1.id,
      startedAt: new Date(Date.now() - 5 * 24 * 60 * 60 * 1000),
      endedAt: new Date(Date.now() - 5 * 24 * 60 * 60 * 1000 + 3 * 60 * 60 * 1000),
      durationMinutes: 180,
    },
  });

  await prisma.task.create({
    data: { clientId: c1.id, title: "Прототип Kanban v2", status: "IN_PROGRESS" },
  });

  const c2 = await prisma.client.create({
    data: {
      userId: user.id,
      name: "GreenLeaf Agency",
      tagline: "Проєкт «Мох і неон»",
      color: pickClientColor(1),
    },
  });
  await prisma.task.create({
    data: { clientId: c2.id, title: "Мудборд та типографіка", status: "TODO" },
  });

  console.log("Demo: demo@freelanceflow.local / demo123");
}

main()
  .then(() => prisma.$disconnect())
  .catch((e) => {
    console.error(e);
    prisma.$disconnect();
    process.exit(1);
  });
