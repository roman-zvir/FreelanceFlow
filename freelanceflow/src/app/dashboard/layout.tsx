import Link from "next/link";
import { redirect } from "next/navigation";
import { getSession } from "@/lib/session";
import { TimerBar } from "@/components/TimerBar";
import { LogoutButton } from "@/components/LogoutButton";

export default async function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const session = await getSession();
  if (!session) redirect("/login");

  return (
    <div className="min-h-screen">
      <header className="border-b border-slate-800 bg-slate-950/80">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
          <Link href="/dashboard" className="text-lg font-bold text-white">
            Freelance<span className="text-violet-400">Flow</span>
          </Link>
          <nav className="flex items-center gap-6 text-sm">
            <Link href="/dashboard" className="text-stone-300 hover:text-white">
              Сузір&apos;я
            </Link>
            <Link
              href="/dashboard/invoices"
              className="text-stone-300 hover:text-white"
            >
              Звіти PDF
            </Link>
            <Link
              href="/dashboard/settings"
              className="text-slate-300 hover:text-white"
            >
              Налаштування
            </Link>
            <LogoutButton />
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-6 py-8 pb-24">{children}</main>
      <TimerBar />
    </div>
  );
}
