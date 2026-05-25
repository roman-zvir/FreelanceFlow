/** Індекс Flow Score (0–100) — власна метрика продуктивності фрілансера в FreelanceFlow */

export type FlowInputs = {
  minutesThisWeek: number;
  tasksTotal: number;
  tasksDone: number;
  timeEntryCount: number;
  hasActiveTimer: boolean;
};

export function computeFlowScore(input: FlowInputs): number {
  const hoursWeek = input.minutesThisWeek / 60;
  const completion =
    input.tasksTotal > 0 ? input.tasksDone / input.tasksTotal : 0;

  let score = 40;
  score += Math.min(30, hoursWeek * 4);
  score += Math.round(completion * 20);
  score += Math.min(10, input.timeEntryCount);
  if (input.hasActiveTimer) score += 5;

  return Math.min(100, Math.max(0, Math.round(score)));
}

export function flowLabel(score: number): string {
  if (score >= 85) return "Глибокий потік";
  if (score >= 65) return "Стабільний ритм";
  if (score >= 40) return "Потрібен фокус";
  return "Перезавантаження";
}

export const CLIENT_COLORS = [
  "#f97316",
  "#14b8a6",
  "#a855f7",
  "#eab308",
  "#ec4899",
  "#22d3ee",
  "#84cc16",
];

export function pickClientColor(index: number) {
  return CLIENT_COLORS[index % CLIENT_COLORS.length];
}
