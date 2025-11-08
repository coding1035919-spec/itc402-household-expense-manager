# models.py
from dataclasses import dataclass
from datetime import date

@dataclass
class Person:
    name: str
    weight: float = 1.0

@dataclass
class Expense:
    kind: str
    base: float
    late_fee: float
    discount: float
    created: str  # ISO date string

    @property
    def total(self):
        t = self.base + self.late_fee - self.discount
        return round(max(0.0, t), 2)
