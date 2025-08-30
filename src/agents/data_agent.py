from .base import Agent
from src.tools.invoice_generator import InvoiceGenerator

class DataAgent(Agent):
    name = "data-agent"

    def __init__(self):
        super().__init__()
        self.ds = InvoiceGenerator()

    def act(self, **kwargs):
        invoices = self.ds.generate_invoice()
        return {"ok": True, "invoices": invoices, "count": len(invoices)}
