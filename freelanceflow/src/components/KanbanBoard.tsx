"use client";

import { useEffect, useState } from "react";
import { Button, Card, Input } from "./ui";

type TaskStatus = "TODO" | "IN_PROGRESS" | "DONE";
import { formatDuration } from "@/lib/time";

type Task = {
  id: string;
  title: string;
  description: string | null;
  status: TaskStatus;
  timeEntries: { durationMinutes: number | null }[];
};

const COLUMNS: { id: TaskStatus; title: string }[] = [
  { id: "TODO", title: "Очікування" },
  { id: "IN_PROGRESS", title: "У польоті" },
  { id: "DONE", title: "Здано" },
];

export function KanbanBoard({ clientId }: { clientId: string }) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");
  const [loading, setLoading] = useState(true);

  async function load() {
    const res = await fetch(`/api/clients/${clientId}`);
    if (res.ok) {
      const data = await res.json();
      setTasks(data.tasks);
    }
    setLoading(false);
  }

  useEffect(() => {
    load();
    const onStop = () => load();
    window.addEventListener("ff-timer-stopped", onStop);
    return () => window.removeEventListener("ff-timer-stopped", onStop);
  }, [clientId]);

  async function addTask(e: React.FormEvent) {
    e.preventDefault();
    if (!title.trim()) return;
    await fetch("/api/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ clientId, title: title.trim() }),
    });
    setTitle("");
    load();
  }

  async function moveTask(taskId: string, status: TaskStatus) {
    await fetch(`/api/tasks/${taskId}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status }),
    });
    load();
  }

  async function startTimer(taskId: string) {
    const res = await fetch("/api/timer", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ taskId }),
    });
    if (!res.ok) {
      const d = await res.json();
      alert(d.error ?? "Помилка");
      return;
    }
    window.location.reload();
  }

  function totalMinutes(task: Task) {
    return task.timeEntries.reduce((s, e) => s + (e.durationMinutes ?? 0), 0);
  }

  if (loading) {
    return <p className="text-slate-400">Завантаження дошки…</p>;
  }

  return (
    <div className="space-y-6">
      <form onSubmit={addTask} className="flex gap-2">
        <Input
          placeholder="Нова місія…"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <Button type="submit">Додати</Button>
      </form>

      <div className="grid gap-4 md:grid-cols-3">
        {COLUMNS.map((col) => (
          <div key={col.id} className="space-y-3">
            <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-500">
              {col.title}
            </h3>
            {tasks
              .filter((t) => t.status === col.id)
              .map((task) => (
                <Card key={task.id} className="!p-4">
                  <p className="font-medium text-white">{task.title}</p>
                  {totalMinutes(task) > 0 && (
                    <p className="mt-1 text-xs text-slate-400">
                      {formatDuration(totalMinutes(task))}
                    </p>
                  )}
                  <div className="mt-3 flex flex-wrap gap-1">
                    {col.id !== "TODO" && (
                      <Button
                        variant="ghost"
                        className="!px-2 !py-1 !text-xs"
                        onClick={() =>
                          moveTask(
                            task.id,
                            col.id === "IN_PROGRESS" ? "TODO" : "IN_PROGRESS",
                          )
                        }
                      >
                        ←
                      </Button>
                    )}
                    {col.id !== "DONE" && (
                      <Button
                        variant="ghost"
                        className="!px-2 !py-1 !text-xs"
                        onClick={() =>
                          moveTask(
                            task.id,
                            col.id === "TODO" ? "IN_PROGRESS" : "DONE",
                          )
                        }
                      >
                        →
                      </Button>
                    )}
                    {col.id !== "DONE" && (
                      <Button
                        variant="secondary"
                        className="!px-2 !py-1 !text-xs"
                        onClick={() => startTimer(task.id)}
                      >
                        ▶ У політ
                      </Button>
                    )}
                  </div>
                </Card>
              ))}
          </div>
        ))}
      </div>
    </div>
  );
}
