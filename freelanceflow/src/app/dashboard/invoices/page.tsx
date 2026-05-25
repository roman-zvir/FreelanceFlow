"use client";

import { useEffect, useState } from "react";
import { Button, Card, Label } from "@/components/ui";

type Client = { id: string; name: string };
type Task = {
  id: string;
  title: string;
  status: string;
  timeEntries: { durationMinutes: number | null }[];
};
type Invoice = {
  id: string;
  number: string;
  totalAmount: number;
  issuedAt: string;
  client: { name: string };
};

export default function InvoicesPage() {
  const [clients, setClients] = useState<Client[]>([]);
  const [clientId, setClientId] = useState("");
  const [tasks, setTasks] = useState<Task[]>([]);
  const [selected, setSelected] = useState<string[]>([]);
  const [invoices, setInvoices] = useState<Invoice[]>([]);

  useEffect(() => {
    fetch("/api/clients").then((r) => r.json()).then(setClients);
    fetch("/api/invoices").then((r) => r.json()).then(setInvoices);
  }, []);

  useEffect(() => {
    if (!clientId) return;
    fetch(`/api/clients/${clientId}`)
      .then((r) => r.json())
      .then((d) => setTasks(d.tasks.filter((t: Task) => t.status === "DONE")));
    setSelected([]);
  }, [clientId]);

  async function createInvoice() {
    const res = await fetch("/api/invoices", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ clientId, taskIds: selected }),
    });
    if (!res.ok) {
      const d = await res.json();
      alert(d.error ?? "Помилка");
      return;
    }
    const inv = await res.json();
    setInvoices((prev) => [inv, ...prev]);
    setSelected([]);
    window.open(`/api/invoices/${inv.id}/pdf`, "_blank");
  }

  return (
    <div className="space-y-8">
      <h1 className="text-2xl font-bold text-white">Звіти для замовника (PDF)</h1>
      <p className="text-sm text-stone-500">
        Тут лише документи — головний екран показує сузір&apos;я уваги, не гроші.
      </p>

      <Card>
        <h2 className="font-medium text-white">Новий звіт</h2>
        <div className="mt-4 space-y-4">
          <div>
            <Label>Клієнт</Label>
            <select
              className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm"
              value={clientId}
              onChange={(e) => setClientId(e.target.value)}
            >
              <option value="">Оберіть клієнта</option>
              {clients.map((c) => (
                <option key={c.id} value={c.id}>
                  {c.name}
                </option>
              ))}
            </select>
          </div>
          {tasks.length > 0 && (
            <div className="space-y-2">
              <Label>Завершені завдання з часом</Label>
              {tasks.map((t) => {
                const min = t.timeEntries.reduce(
                  (s, e) => s + (e.durationMinutes ?? 0),
                  0,
                );
                if (min === 0) return null;
                return (
                  <label
                    key={t.id}
                    className="flex cursor-pointer items-center gap-2 text-sm text-slate-300"
                  >
                    <input
                      type="checkbox"
                      checked={selected.includes(t.id)}
                      onChange={(e) =>
                        setSelected((prev) =>
                          e.target.checked
                            ? [...prev, t.id]
                            : prev.filter((id) => id !== t.id),
                        )
                      }
                    />
                    {t.title} ({(min / 60).toFixed(2)} год)
                  </label>
                );
              })}
            </div>
          )}
          <Button
            onClick={createInvoice}
            disabled={!clientId || selected.length === 0}
          >
            Згенерувати PDF
          </Button>
        </div>
      </Card>

      <Card>
        <h2 className="font-medium text-white">Історія</h2>
        <ul className="mt-4 space-y-2">
          {invoices.map((inv) => (
            <li
              key={inv.id}
              className="flex items-center justify-between text-sm text-slate-300"
            >
              <span>
                {inv.number} · {inv.client.name} · {inv.totalAmount.toFixed(2)} грн
              </span>
              <a
                href={`/api/invoices/${inv.id}/pdf`}
                className="text-indigo-400 hover:underline"
                target="_blank"
                rel="noreferrer"
              >
                PDF
              </a>
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
