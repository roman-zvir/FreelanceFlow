"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { starPosition, sessionsLabel } from "@/lib/constellation";
import { formatDuration } from "@/lib/time";
import { Button, Card, Input, Label } from "./ui";

type Star = {
  id: string;
  name: string;
  codename: string | null;
  color: string;
  taskCount: number;
  minutesWeek: number;
  brightness: number;
};

type Stats = {
  focusSessions: number;
  hoursFocused: number;
  contractsClosed: number;
  stars: Star[];
  activeMission: { task: string; client: string; color: string } | null;
};

export function ConstellationDashboard() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [name, setName] = useState("");
  const [codename, setCodename] = useState("");

  async function load() {
    const res = await fetch("/api/stats");
    if (res.ok) setStats(await res.json());
  }

  useEffect(() => {
    load();
    const onStop = () => load();
    window.addEventListener("ff-timer-stopped", onStop);
    return () => window.removeEventListener("ff-timer-stopped", onStop);
  }, []);

  async function addClient(e: React.FormEvent) {
    e.preventDefault();
    await fetch("/api/clients", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, tagline: codename }),
    });
    setName("");
    setCodename("");
    load();
  }

  const stars = stats?.stars ?? [];

  return (
    <div className="space-y-8">
      <div>
        <p className="text-xs font-bold uppercase tracking-[0.25em] text-violet-400">
          Сузір&apos;я контрактів
        </p>
        <h1 className="mt-2 text-3xl font-bold text-white">
          Куди ви зараз «летите» з проєктами
        </h1>
        <p className="mt-2 max-w-xl text-sm text-stone-400">
          Кожна зірка — клієнт. Яскравість — скільки часу ви приділили йому цього
          тижня. Це не гроші й не «пульс» — це карта уваги.
        </p>
      </div>

      {stats?.activeMission && (
        <Card className="border-violet-500/40 bg-violet-950/30">
          <p className="text-xs uppercase tracking-wide text-violet-300">
            Зараз у польоті
          </p>
          <p className="mt-1 text-lg font-semibold text-white">
            {stats.activeMission.task}
          </p>
          <p className="text-sm text-stone-400">
            орбіта:{" "}
            <span style={{ color: stats.activeMission.color }}>
              {stats.activeMission.client}
            </span>
          </p>
        </Card>
      )}

      <div className="grid gap-6 lg:grid-cols-5">
        <Card className="relative min-h-[320px] overflow-hidden lg:col-span-3">
          <div className="constellation-bg absolute inset-0 opacity-60" />
          <div className="relative h-[280px] w-full">
            {stars.length === 0 && (
              <p className="absolute inset-0 flex items-center justify-center text-sm text-stone-500">
                Додайте першого клієнта — з&apos;явиться перша зірка
              </p>
            )}
            {stars.map((s, i) => {
              const pos = starPosition(i, stars.length);
              const size = 12 + Math.min(s.taskCount, 6) * 2;
              return (
                <Link
                  key={s.id}
                  href={`/dashboard/clients/${s.id}`}
                  className="group absolute -translate-x-1/2 -translate-y-1/2 transition-transform hover:scale-110"
                  style={{ left: `${pos.left}%`, top: `${pos.top}%` }}
                  title={`${s.name}${s.minutesWeek ? ` · ${formatDuration(s.minutesWeek)}` : ""}`}
                >
                  <span
                    className="block rounded-full shadow-lg ring-2 ring-white/20 transition group-hover:ring-white/50"
                    style={{
                      width: size,
                      height: size,
                      backgroundColor: s.color,
                      opacity: s.brightness,
                      boxShadow: `0 0 ${size * 2}px ${s.color}`,
                    }}
                  />
                  <span className="pointer-events-none absolute left-1/2 top-full mt-1 hidden -translate-x-1/2 whitespace-nowrap rounded bg-stone-900 px-2 py-0.5 text-[10px] text-white group-hover:block">
                    {s.name}
                  </span>
                </Link>
              );
            })}
          </div>
        </Card>

        <div className="flex flex-col gap-4 lg:col-span-2">
          {stats && (
            <>
              <Card>
                <p className="text-xs text-stone-500">Сеанси фокусу (тиждень)</p>
                <p className="mt-1 text-3xl font-bold text-violet-300">
                  {stats.focusSessions}
                </p>
                <p className="text-xs text-stone-500">
                  {sessionsLabel(stats.focusSessions)}
                </p>
              </Card>
              <Card>
                <p className="text-xs text-stone-500">Час у роботі</p>
                <p className="mt-1 text-3xl font-bold text-white">
                  {stats.hoursFocused} год
                </p>
              </Card>
              <Card>
                <p className="text-xs text-stone-500">Контракти здано</p>
                <p className="mt-1 text-3xl font-bold text-emerald-400">
                  {stats.contractsClosed}
                </p>
                <p className="text-xs text-stone-500">цей тиждень</p>
              </Card>
            </>
          )}
        </div>
      </div>

      <Card>
        <h2 className="font-semibold text-white">Нова зірка (клієнт)</h2>
        <p className="mt-1 text-xs text-stone-500">
          Кодове ім&apos;я — як у коміксі: «Нічний ринок», «Студія Айри»…
        </p>
        <form onSubmit={addClient} className="mt-4 grid gap-4 sm:grid-cols-3">
          <div>
            <Label>Назва клієнта / студії</Label>
            <Input value={name} onChange={(e) => setName(e.target.value)} required />
          </div>
          <div>
            <Label>Кодове ім&apos;я</Label>
            <Input
              placeholder="Операція «Сузір'я»"
              value={codename}
              onChange={(e) => setCodename(e.target.value)}
            />
          </div>
          <div className="flex items-end">
            <Button type="submit" variant="accent">
              Додати на небо
            </Button>
          </div>
        </form>
      </Card>

      <div>
        <h2 className="mb-4 text-lg font-semibold text-white">Відкрити дошку контрактів</h2>
        <div className="grid gap-3 sm:grid-cols-2">
          {stars.map((s) => (
            <Link key={s.id} href={`/dashboard/clients/${s.id}`}>
              <Card
                className="transition hover:border-violet-500/40"
                style={{ borderLeftWidth: 4, borderLeftColor: s.color }}
              >
                <div className="flex justify-between">
                  <h3 className="font-semibold text-white">{s.name}</h3>
                  <span
                    className="text-xs text-stone-500"
                    style={{ color: s.color }}
                  >
                    {s.taskCount} місій
                  </span>
                </div>
                {s.codename && (
                  <p className="mt-1 font-mono text-xs text-violet-300/90">
                    «{s.codename}»
                  </p>
                )}
                {s.minutesWeek > 0 && (
                  <p className="mt-2 text-xs text-stone-500">
                    Увага цього тижня: {formatDuration(s.minutesWeek)}
                  </p>
                )}
              </Card>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}
