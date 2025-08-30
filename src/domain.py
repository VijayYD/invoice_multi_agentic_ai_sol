from dataclasses import dataclass
from datetime import date
from typing import List

@dataclass
class LineItem:
    sku: str
    description: str
    quantity: float
    unit_price: float
    tax_rate: float = 0.18

    @property
    def subtotal(self) -> float:
        return self.quantity * self.unit_price

    @property
    def tax(self) -> float:
        return self.subtotal * self.tax_rate

@dataclass
class Invoice:
    invoice_date: date
    number: str
    bill_to: str
    bill_to_email: str
    line_items: List[LineItem]
    notes: str = ""

    @property
    def total_before_tax(self) -> float:
        return sum(li.subtotal for li in self.line_items)

    @property
    def total_tax(self) -> float:
        return sum(li.tax for li in self.line_items)

    @property
    def grand_total(self) -> float:
        return self.total_before_tax + self.total_tax
