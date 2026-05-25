"use client";

import { useEffect, useState } from "react";
import { Button, Card, Input, Label } from "@/components/ui";

export default function SettingsPage() {
  const [name, setName] = useState("");
  const [hourlyRate, setHourlyRate] = useState(45);
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    fetch("/api/user")
      .then((r) => r.json())
      .then((u) => {
        setName(u.name ?? "");
        setHourlyRate(u.hourlyRate);
      });
  }, []);

  async function save(e: React.FormEvent) {
    e.preventDefault();
    await fetch("/api/user", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, hourlyRate: Number(hourlyRate) }),
    });
    setSaved(true);
    setTimeout(() => setSaved(false), 2000);
  }

  return (
    <div className="max-w-lg space-y-6">
      <h1 className="text-2xl font-bold text-white">Налаштування</h1>
      <Card>
        <form onSubmit={save} className="space-y-4">
          <div>
            <Label>Ім&apos;я у рахунках</Label>
            <Input value={name} onChange={(e) => setName(e.target.value)} />
          </div>
          <div>
            <Label>Погодинна ставка (грн)</Label>
            <Input
              type="number"
              min={1}
              step={0.01}
              value={hourlyRate}
              onChange={(e) => setHourlyRate(Number(e.target.value))}
            />
          </div>
          <Button type="submit">Зберегти</Button>
          {saved && <p className="text-sm text-emerald-400">Збережено</p>}
        </form>
      </Card>
    </div>
  );
}
