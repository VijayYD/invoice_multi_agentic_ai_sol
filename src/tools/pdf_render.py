from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from ..domain import Invoice

class PDFRenderer:
    def __init__(self, outdir="out"):
        self.outdir = Path(outdir)
        self.outdir.mkdir(exist_ok=True)

    def render(self, invoice: Invoice) -> str:
        filename = f"{invoice.number}.pdf"
        path = self.outdir / filename
        c = canvas.Canvas(str(path), pagesize=A4)
        c.setFont("Helvetica", 12)
        c.drawString(100, 800, f"Invoice Number: {invoice.number}")
        c.drawString(100, 780, f"Date: {invoice.invoice_date.isoformat()}")
        c.drawString(100, 760, f"Bill To: {invoice.bill_to}")
        c.drawString(100, 740, f"Email: {invoice.bill_to_email}")

        y = 700
        for li in invoice.line_items:
            c.drawString(100, y, f"{li.sku} - {li.description} x {li.quantity} @ {li.unit_price} = {li.subtotal}")
            y -= 20

        c.drawString(100, y-20, f"Subtotal: {invoice.total_before_tax}")
        c.drawString(100, y-40, f"Tax: {invoice.total_tax}")
        c.drawString(100, y-60, f"Grand Total: {invoice.grand_total}")
        c.save()
        return str(path)
