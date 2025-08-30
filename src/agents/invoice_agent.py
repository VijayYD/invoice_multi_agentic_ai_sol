from .base import Agent
from src.tools.pdf_render import PDFRenderer

class InvoiceAgent(Agent):
    name = "invoice-agent"

    def __init__(self):
        super().__init__()
        self.renderer = PDFRenderer()

    def act(self, **kwargs):
        invoices = kwargs.get("invoices", [])
        if not invoices:
            return {"ok": False, "error": "No invoices to render"}
        paths = [self.renderer.render(inv) for inv in invoices]
        return {"ok": True, "paths": paths}
