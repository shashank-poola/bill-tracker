# Screens Reference

This document describes each screen in the Expense Splitter app and how they connect.

## Navigation

All screens are reachable from the **sidebar radio menu**:

```
Home
Add expense
Group members
Balance summary
```

The sidebar also shows a live count of members and expenses.

---

## Home

**Purpose:** Dashboard and entry point.

**What you see:**

- Three metrics: group member count, total expenses, total amount spent
- Quick-start instructions (3 steps)
- Up to 5 most recent expenses
- **Reset all data** button (restores defaults)

**When to use:** First landing page; quick overview of group activity.

---

## Add expense

**Purpose:** Record a new shared expense.

**Form fields:**

| Field | Description |
|-------|-------------|
| Description | What the expense was for (e.g. "Dinner") |
| Amount | Total cost in dollars |
| Paid by | Dropdown of group members — who fronted the money |
| Split among | Multi-select — who shares the cost (defaults to everyone) |
| Date | When the expense occurred |

**Validation:**

- At least 2 members must exist
- Description cannot be empty
- At least one person must be selected for splitting

**Below the form:** A list of all expenses with a **Delete** button on each.

**Example:** Alice pays $90 for dinner split among Alice, Bob, and Charlie → each owes $30. Alice's net credit is +$60 (Bob and Charlie each owe her $30).

---

## Group members

**Purpose:** Manage who is in the sharing group.

**Actions:**

- **Add member** — enter a name and submit (must be unique)
- **Remove member** — deletes the member and any expenses they are involved in

**Display:** Each member card shows how many expenses they are part of.

**Default members on first load:** Alice, Bob, Charlie.

---

## Balance summary

**Purpose:** See who owes whom and how to settle up.

**Sections:**

### 1. Net balances table

| Column | Meaning |
|--------|---------|
| Member | Person's name |
| Total paid | Sum of expenses they paid for |
| Total share | Sum of their fair shares across all expenses |
| Net balance | `Total paid − Total share` (positive = owed money) |
| Status | Owed / Owes / Settled |

### 2. Who owes whom

Settlement suggestions using the minimum number of payments.

Example output:

```
Bob pays Alice → $30.00
Charlie pays Alice → $30.00
```

### 3. Expense breakdown

Full table of every expense with date, amount, payer, participants, and per-person share.

---

## Typical user flow

```mermaid
sequenceDiagram
    actor User
    participant Members as Group members
    participant Add as Add expense
    participant Balance as Balance summary

    User->>Members: Add friends to the group
    User->>Add: Record dinner ($90, Alice paid, split 3 ways)
    User->>Add: Record Uber ($24, Bob paid, split 2 ways)
    User->>Balance: View net balances
    Balance-->>User: Charlie pays Alice $30
```

## Screen dependencies

| Screen | Requires |
|--------|----------|
| Home | None (works with empty state) |
| Add expense | ≥ 2 members |
| Group members | None |
| Balance summary | ≥ 1 expense for meaningful data |
