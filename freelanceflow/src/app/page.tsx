import Link from "next/link";
import { getSession } from "@/lib/session";
import { redirect } from "next/navigation";
import { Button } from "@/components/ui";

export default async function HomePage() {
  const session = await getSession();
  if (session) redirect("/dashboard");

  return (
    <main className="relative min-h-screen overflow-hidden px-6 py-12">
      <div className="constellation-bg pointer-events-none absolute inset-0 opacity-40" />

      <div className="relative mx-auto max-w-5xl">
        <header className="flex items-center justify-between">
          <span className="text-xl font-bold tracking-tight text-white">
            Freelance<span className="text-violet-400">Flow</span>
          </span>
          <Link href="/login" className="text-sm text-stone-400 hover:text-white">
            Увійти
          </Link>
        </header>

        <section className="mt-20 text-center lg:mt-28">
          <p className="mx-auto inline-block rounded-full border border-violet-500/30 bg-violet-500/10 px-4 py-1 text-xs font-medium text-violet-200">
            Фріланс як карта місій, не як Excel
          </p>

          <h1 className="mx-auto mt-8 max-w-3xl text-4xl font-black leading-tight text-white md:text-6xl">
            Ваші клієнти —{" "}
            <span className="bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent">
              сузір&apos;я контрактів
            </span>
          </h1>

          <p className="mx-auto mt-6 max-w-2xl text-lg text-stone-400">
            Кожен проєкт — зірка на небосхилі. Кожне завдання — місія на Kanban.
            Таймер фіксує «політ у фокусі». PDF — звіт замовнику, коли місії здані.
            Без графіків про гроші на головному екрані.
          </p>

          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Link href="/register">
              <Button>Побудувати своє небо</Button>
            </Link>
            <Link href="/login">
              <Button variant="ghost">Демо-вхід</Button>
            </Link>
          </div>
        </section>

        <div className="mx-auto mt-20 grid max-w-3xl gap-4 text-left sm:grid-cols-3">
          {[
            {
              t: "Сузір'я",
              d: "Бачите, кому приділяєте увагу — яскравість зірки, не цифри в таблиці.",
            },
            {
              t: "Місії",
              d: "Kanban: очікування → у польоті → здано.",
            },
            {
              t: "Звіт",
              d: "PDF лише коли треба — окремий розділ, не головна сторінка.",
            },
          ].map((item) => (
            <div
              key={item.t}
              className="rounded-2xl border border-stone-800/80 bg-stone-900/50 p-5"
            >
              <h3 className="font-semibold text-violet-300">{item.t}</h3>
              <p className="mt-2 text-sm text-stone-400">{item.d}</p>
            </div>
          ))}
        </div>

        <p className="mt-16 text-center text-xs text-stone-600">
          Навчальний проєкт · Управління ІТ-проєктами · НУЛП
        </p>
      </div>
    </main>
  );
}
