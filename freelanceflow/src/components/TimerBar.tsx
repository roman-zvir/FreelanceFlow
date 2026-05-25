"use client";

import { useCallback, useEffect, useState } from "react";
import { Button } from "./ui";
import { formatDuration } from "@/lib/time";

type ActiveTimer = {
  startedAt: string;
  task: { title: string; client: { name: string; color: string } };
};

export function TimerBar() {
  const [active, setActive] = useState<ActiveTimer | null>(null);
  const [elapsed, setElapsed] = useState(0);

  const load = useCallback(async () => {
    const res = await fetch("/api/timer");
    if (res.ok) setActive(await res.json());
    else setActive(null);
  }, []);

  useEffect(() => {
    load();
    const id = setInterval(load, 15000);
    return () => clearInterval(id);
  }, [load]);

  useEffect(() => {
    if (!active) return;
    const tick = () => {
      const start = new Date(active.startedAt).getTime();
      setElapsed(Math.floor((Date.now() - start) / 60000));
    };
    tick();
    const id = setInterval(tick, 1000);
    return () => clearInterval(id);
  }, [active]);

  async function stop() {
    await fetch("/api/timer", { method: "DELETE" });
    setActive(null);
    window.dispatchEvent(new Event("ff-timer-stopped"));
  }

  if (!active) return null;

  return (
    <div className="fixed bottom-4 left-1/2 z-50 flex -translate-x-1/2 items-center gap-4 rounded-full border border-violet-500/50 bg-stone-950/95 px-6 py-3 shadow-2xl shadow-violet-500/20">
      <span
        className="h-2 w-2 animate-pulse rounded-full"
        style={{ backgroundColor: active.task.client.color }}
      />
      <div className="text-sm">
        <span className="text-[10px] font-bold uppercase tracking-wider text-violet-300">
          У польоті
        </span>
        <span className="ml-2 font-medium text-white">{active.task.title}</span>
        <span className="text-stone-500"> · {active.task.client.name} · </span>
        <span className="font-mono text-violet-200">{formatDuration(elapsed)}</span>
      </div>
      <Button variant="danger" onClick={stop} className="!py-1.5 !text-xs">
        Приземлитись
      </Button>
    </div>
  );
}
