import { jsPDF } from "jspdf";

export type InvoiceLine = {
  title: string;
  hours: number;
  amount: number;
};

export function buildInvoicePdf(opts: {
  number: string;
  clientName: string;
  freelancerName: string;
  issuedAt: Date;
  hourlyRate: number;
  lines: InvoiceLine[];
  totalHours: number;
  totalAmount: number;
}) {
  const doc = new jsPDF();
  const dateStr = opts.issuedAt.toLocaleDateString("uk-UA");

  doc.setFontSize(22);
  doc.setTextColor(249, 115, 22);
  doc.text("FreelanceFlow", 20, 22);
  doc.setTextColor(0, 0, 0);
  doc.setFontSize(11);
  doc.text("Рахунок за Flow Session · години з таймера", 20, 30);
  doc.setFontSize(14);
  doc.text(`№ ${opts.number}`, 20, 40);
  doc.setFontSize(11);
  doc.text(`Дата: ${dateStr}`, 20, 48);
  doc.text(`Виконавець: ${opts.freelancerName}`, 20, 56);
  doc.text(`Замовник: ${opts.clientName}`, 20, 64);
  doc.text(`Ставка: ${opts.hourlyRate.toFixed(2)} грн/год`, 20, 72);

  let y = 86;
  doc.setFontSize(10);
  doc.text("Завдання", 20, y);
  doc.text("Години", 120, y);
  doc.text("Сума", 160, y);
  y += 8;
  doc.line(20, y, 190, y);
  y += 8;

  for (const line of opts.lines) {
    doc.text(line.title.slice(0, 48), 20, y);
    doc.text(line.hours.toFixed(2), 120, y);
    doc.text(`${line.amount.toFixed(2)} грн`, 160, y);
    y += 8;
  }

  y += 4;
  doc.line(20, y, 190, y);
  y += 10;
  doc.setFontSize(12);
  doc.text(`Разом годин: ${opts.totalHours.toFixed(2)}`, 20, y);
  y += 8;
  doc.text(`До сплати: ${opts.totalAmount.toFixed(2)} грн`, 20, y);

  return doc;
}
