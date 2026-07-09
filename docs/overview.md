# Expense Splitter — Project Overview

Expense Splitter is a **Streamlit web app** that helps friends split shared bills fairly. Add group members, record who paid for what, and instantly see who owes whom — with suggested settlements to minimize payments.

## Problem it solves

When a group shares meals, trips, or household costs, tracking who paid and who owes what gets messy fast. This app keeps a running ledger and computes the simplest way to settle up.

## Core features

| Feature | Description |
|---------|-------------|
| **Group members** | Add and remove people in your sharing group |
| **Add expenses** | Record amount, payer, and who splits the cost |
| **Equal splits** | Each selected member pays an equal share |
| **Balance summary** | Net balance per person and settlement suggestions |
| **Session storage** | Data persists while the browser session is open |

## Tech stack

- **Python 3.13+**
- **Streamlit** — interactive web UI
- **Pandas** — tabular display of balances and expenses

## Quick start

```bash
# Install dependencies
pip install -e .

# Run the app
streamlit run src/app.py
```

The app opens at `http://localhost:8501`.

## Screen flow

```
Home  →  Add expense  →  Group members  →  Balance summary
  ↑___________________________________________|
```

Use the sidebar to navigate between screens at any time.

## Project structure

```
bill-tracker/
├── src/
│   ├── app.py              # Streamlit entry point
│   ├── models.py           # Member & Expense data classes
│   ├── balance.py          # Balance & settlement logic
│   ├── storage.py          # Session state helpers
│   └── screens/            # UI screens
├── docs/                   # Documentation
├── pyproject.toml
└── README.md
```

## Further reading

- [Architecture](architecture.md) — how modules connect
- [Screens](screens.md) — screen-by-screen reference
- [User guide](user-guide.md) — step-by-step usage
