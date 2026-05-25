export function minutesBetween(start: Date, end: Date) {
  return Math.max(0, Math.round((end.getTime() - start.getTime()) / 60000));
}

export function formatDuration(minutes: number) {
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  if (h === 0) return `${m} хв`;
  return `${h} год ${m} хв`;
}

export function formatHoursDecimal(minutes: number) {
  return Math.round((minutes / 60) * 100) / 100;
}
