from collections import defaultdict

from models import Expense


def compute_net_balances(
    members: list[str], expenses: list[Expense]
) -> dict[str, float]:
    """Positive balance = others owe this person; negative = they owe others."""
    balances: dict[str, float] = {name: 0.0 for name in members}

    for expense in expenses:
        share = expense.share_per_person
        payer = expense.paid_by

        for participant in expense.split_among:
            if participant == payer:
                balances[payer] += expense.amount - share
            else:
                balances[participant] -= share
                balances[payer] += share

    return balances


def compute_settlements(balances: dict[str, float]) -> list[tuple[str, str, float]]:
    """Greedy settlement: minimize number of transactions."""
    creditors: list[list[float | str]] = [
        [name, round(amount, 2)]
        for name, amount in balances.items()
        if amount > 0.01
    ]
    debtors: list[list[float | str]] = [
        [name, round(-amount, 2)]
        for name, amount in balances.items()
        if amount < -0.01
    ]

    settlements: list[tuple[str, str, float]] = []
    i, j = 0, 0

    while i < len(creditors) and j < len(debtors):
        pay_amount = min(creditors[i][1], debtors[j][1])  # type: ignore[arg-type]
        if pay_amount > 0.01:
            settlements.append(
                (str(debtors[j][0]), str(creditors[i][0]), round(pay_amount, 2))
            )
        creditors[i][1] = round(creditors[i][1] - pay_amount, 2)  # type: ignore[operator]
        debtors[j][1] = round(debtors[j][1] - pay_amount, 2)  # type: ignore[operator]

        if creditors[i][1] < 0.01:
            i += 1
        if debtors[j][1] < 0.01:
            j += 1

    return settlements


def expense_summary(expenses: list[Expense]) -> dict[str, defaultdict[str, float]]:
    """Per-person breakdown of paid vs owed amounts."""
    summary: dict[str, defaultdict[str, float]] = {
        "paid": defaultdict(float),
        "owed": defaultdict(float),
    }

    for expense in expenses:
        summary["paid"][expense.paid_by] += expense.amount
        share = expense.share_per_person
        for participant in expense.split_among:
            summary["owed"][participant] += share

    return summary
