import Link from "next/link";
import { KanbanBoard } from "@/components/KanbanBoard";
import { prisma } from "@/lib/prisma";
import { getSession } from "@/lib/session";
import { notFound, redirect } from "next/navigation";

type Props = { params: Promise<{ id: string }> };

export default async function ClientBoardPage({ params }: Props) {
  const session = await getSession();
  if (!session) redirect("/login");
  const { id } = await params;

  const client = await prisma.client.findFirst({
    where: { id, userId: session.userId },
  });
  if (!client) notFound();

  return (
    <div className="space-y-6">
      <div>
        <Link href="/dashboard" className="text-sm text-violet-400 hover:underline">
          ← Сузір&apos;я
        </Link>
        <div className="mt-2 flex items-center gap-3">
          <span
            className="h-4 w-4 rounded-full"
            style={{ backgroundColor: client.color }}
          />
          <h1 className="text-2xl font-bold text-white">{client.name}</h1>
        </div>
        {client.tagline && (
          <p className="mt-1 text-sm italic text-stone-400">{client.tagline}</p>
        )}
      </div>
      <KanbanBoard clientId={client.id} />
    </div>
  );
}
