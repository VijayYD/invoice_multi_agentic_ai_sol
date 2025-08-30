import os
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter


class InvoiceGenerator:
    def __init__(self, template_path="sample.pdf", output_dir="invoices"):
        self.template_path = template_path
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def generate_invoice(self, invoice_number, client_name, items, total_amount):
        """
        Generate a PDF invoice by overlaying dynamic content on a template.
        :param invoice_number: str
        :param client_name: str
        :param items: list of tuples [(desc, qty, price)]
        :param total_amount: float
        :return: output file path
        """
        # Step 1: Create overlay PDF with dynamic content
        overlay_path = os.path.join(self.output_dir, "overlay.pdf")
        c = canvas.Canvas(overlay_path, pagesize=A4)

        # Example placement — adjust (x,y) to match your template
        c.drawString(400, 800, f"Invoice #{invoice_number}")
        c.drawString(50, 750, f"Client: {client_name}")
        c.drawString(50, 730, f"Date: {datetime.today().strftime('%Y-%m-%d')}")

        y = 700
        for desc, qty, price in items:
            c.drawString(50, y, desc)
            c.drawString(300, y, str(qty))
            c.drawString(400, y, f"${price:.2f}")
            y -= 20

        c.drawString(400, y - 20, f"Total: ${total_amount:.2f}")
        c.save()

        # Step 2: Merge overlay with template
        template = PdfReader(open(self.template_path, "rb"))
        overlay = PdfReader(open(overlay_path, "rb"))

        writer = PdfWriter()
        page = template.pages[0]
        page.merge_page(overlay.pages[0])
        writer.add_page(page)

        output_path = os.path.join(self.output_dir, f"invoice_{invoice_number}.pdf")
        with open(output_path, "wb") as f:
            writer.write(f)

        return output_path