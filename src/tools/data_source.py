from datetime import date
from src.domain import Invoice, LineItem

class DataSource:
    def fetch_today(self):
        # Mocked example — in production, replace with DB/API call
        today = date.today()
        invoice = Invoice(
            invoice_date=today,
            number=f"INV-{today.strftime('%Y%m%d')}",
            bill_to="Demo Client",
            bill_to_email="client@example.com",
            line_items=[
                LineItem(sku="001", description="Product A", quantity=2, unit_price=50),
                LineItem(sku="002", description="Product B", quantity=1, unit_price=100),
            ],
            notes="Thank you for your business."
        )
        return [invoice]


