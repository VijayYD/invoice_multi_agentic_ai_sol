from .base import Agent
from src.tools.mailer import Mailer
from datetime import date

class EmailAgent(Agent):
    name = "email-agent"

    def __init__(self):
        super().__init__()
        self.mailer = Mailer()

    def act(self, **kwargs):
        paths = kwargs.get("paths", [])
        count = kwargs.get("count", len(paths))
        if not paths:
            return {"ok": False, "error": "No attachments"}
        subject = f"Daily Invoices – {date.today().isoformat()} ({count})"
        body = ("Please find attached today's invoices.\n\n"
                "This is an automated email. Reply if anything looks off.")
        self.mailer.send(subject, body, paths)
        return {"ok": True, "delivered": len(paths)}
