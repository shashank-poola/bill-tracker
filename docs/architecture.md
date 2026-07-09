# Architecture

This document describes how the Expense Splitter is structured and how data flows through the application.

## High-level diagram

```mermaid
flowchart TD
    subgraph UI["Streamlit UI (src/screens/)"]
        Home
        AddExpense["Add expense"]
        Members["Group members"]
        Balance["Balance summary"]
    end

    subgraph Core["Core logic (src/)"]
        Models["models.py"]
        BalanceLogic["balance.py"]
        Storage["storage.py"]
    end

    App["app.py"] --> UI
    UI --> Storage
    Storage --> Models
    Balance --> BalanceLogic
    BalanceLogic --> Models
    Storage --> SessionState["st.session_state"]
```

## Modules

### `app.py` — Entry point

- Configures Streamlit page settings (title, layout, icon).
- Initializes session state via `storage.init_session_state()`.
- Renders sidebar navigation and dispatches to the selected screen.

### `models.py` — Data models

| Class | Fields | Purpose |
|-------|--------|---------|
| `Member` | `name`, `id` | A person in the group |
| `Expense` | `description`, `amount`, `paid_by`, `split_among`, `expense_date`, `id` | A shared expense record |

`Expense.share_per_person` is a computed property: `amount / len(split_among)`.

### `storage.py` — Session state

Wraps `st.session_state` with typed helpers:

- `init_session_state()` — seed default members and empty expense list
- `add_member()` / `remove_member()` — manage group roster
- `add_expense()` / `remove_expense()` — manage expense ledger
- `clear_all()` — reset to defaults

Removing a member also removes any expenses they paid or participated in.

### `balance.py` — Settlement logic

Three pure functions with no Streamlit dependency (easy to test):

#### `compute_net_balances(members, expenses)`

For each expense:

1. Calculate `share = amount / len(split_among)`.
2. Each non-payer participant owes `share` (balance decreases).
3. The payer is credited `share` for each other participant.

Result: positive balance = others owe you; negative = you owe others.

#### `compute_settlements(balances)`

Greedy two-pointer algorithm:

1. Split members into creditors (positive balance) and debtors (negative balance).
2. Match largest debtor to largest creditor.
3. Record a payment for the smaller amount and repeat.

Produces the minimum number of transactions to settle all debts.

#### `expense_summary(expenses)`

Returns per-person totals for "paid" and "owed" columns in the balance table.

### `screens/` — UI layer

Each screen is a `render()` function with no shared base class. Screens read/write state only through `storage` and call `balance` for calculations.

| File | Responsibility |
|------|----------------|
| `home.py` | Dashboard with metrics and recent expenses |
| `add_expense.py` | Expense form and expense list with delete |
| `members.py` | Member form and member list with remove |
| `balance_summary.py` | Net balances, settlements, expense breakdown |

## Data persistence

Data lives in **Streamlit session state** (`st.session_state`). It survives page navigation and reruns within the same browser tab but is **not persisted to disk**. Closing the tab clears all data.

## Design decisions

1. **Equal splits only** — keeps the first version simple; every selected member pays the same share.
2. **Pure balance logic** — `balance.py` has no UI imports, making it testable in isolation.
3. **Sidebar navigation** — single-page app pattern avoids Streamlit multipage file conventions while keeping four clear screens.
4. **Default members** — Alice, Bob, Charlie are pre-loaded so the app is demo-ready on first launch.

## Extension points

Future enhancements could add:

- Unequal / percentage-based splits
- JSON or SQLite persistence
- Export to CSV or PDF
- Multiple groups / trips
- Currency selection
