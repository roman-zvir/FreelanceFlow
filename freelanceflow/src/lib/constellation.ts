/** Позиції «зірок» (клієнтів) на небосхилі дашборду */

export function starPosition(index: number, total: number) {
  const angle = (index / Math.max(total, 1)) * Math.PI * 2 - Math.PI / 2;
  const radius = 38;
  return {
    left: 50 + Math.cos(angle) * radius,
    top: 48 + Math.sin(angle) * radius,
  };
}

export function brightnessFromMinutes(minutes: number, maxMinutes: number) {
  if (minutes <= 0) return 0.25;
  const ratio = minutes / Math.max(maxMinutes, 1);
  return 0.35 + ratio * 0.65;
}

export function sessionsLabel(count: number): string {
  if (count === 0) return "Ще не було сеансів";
  if (count === 1) return "1 сеанс фокусу";
  if (count < 5) return `${count} сеанси фокусу`;
  return `${count} сеансів фокусу`;
}
