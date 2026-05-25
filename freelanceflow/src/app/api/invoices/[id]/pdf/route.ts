import { NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";
import { requireUserId } from "@/lib/session";
import { buildInvoicePdf } from "@/lib/pdf";

type Params = { params: Promise<{ id: string }> };

export async function GET(_req: Request, { params }: Params) {
  const userId = await requireUserId();
  const { id } = await params;

  const invoice = await prisma.invoice.findFirst({
    where: { id, userId },
    include: { client: true, user: true },
  });
  if (!invoice) {
    return NextResponse.json({ error: "Not found" }, { status: 404 });
  }

  const lines = JSON.parse(invoice.lineItems) as {
    title: string;
    hours: number;
    amount: number;
  }[];

  const doc = buildInvoicePdf({
    number: invoice.number,
    clientName: invoice.client.name,
    freelancerName: invoice.user.name ?? invoice.user.email,
    issuedAt: invoice.issuedAt,
    hourlyRate: invoice.hourlyRate,
    lines,
    totalHours: invoice.totalHours,
    totalAmount: invoice.totalAmount,
  });

  const buffer = Buffer.from(doc.output("arraybuffer"));
  return new NextResponse(buffer, {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": `attachment; filename="${invoice.number}.pdf"`,
    },
  });
}
