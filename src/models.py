from dataclasses import dataclass, field
from datetime import date
from uuid import uuid4


@dataclass
class Member:
    name: str
    id: str = field(default_factory=lambda: str(uuid4())[:8])


@dataclass
class Expense:
    description: str
    amount: float
    paid_by: str
    split_among: list[str]
    expense_date: date = field(default_factory=date.today)
    id: str = field(default_factory=lambda: str(uuid4())[:8])

    @property
    def share_per_person(self) -> float:
        if not self.split_among:
            return 0.0
        return self.amount / len(self.split_among)
