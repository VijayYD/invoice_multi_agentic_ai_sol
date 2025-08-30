from typing import Dict
from tenacity import retry, stop_after_attempt, wait_exponential
from agents.data_agent import DataAgent
from agents.invoice_agent import InvoiceAgent
from agents.email_agent import EmailAgent
from agents.supervisor_agent import SupervisorAgent

class Orchestrator:
    def __init__(self):
        self.data = DataAgent()
        self.invoice = InvoiceAgent()
        self.email = EmailAgent()
        self.supervisor = SupervisorAgent()

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=2, min=1, max=30))
    def run_once(self) -> Dict:
        step1 = self.data.act()
        if not step1.get("ok") or step1.get("count", 0) == 0:
            return self.supervisor.act(status="no-data", step1=step1, message="No invoices for today")
        step2 = self.invoice.act(invoices=step1["invoices"])
        if not step2.get("ok"):
            return self.supervisor.act(status="render-failed", step1=step1, step2=step2)
        step3 = self.email.act(paths=step2["paths"], count=step1["count"])
        if not step3.get("ok"):
            return self.supervisor.act(status="email-failed", step1=step1, step2=step2, step3=step3)
        return self.supervisor.act(status="success", step1=step1, step2=step2, step3=step3)
