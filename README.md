# Expense Splitter

Split bills among friends, add expenses, and see who owes whom.

Built with **Streamlit** and **Python**.

## Features

- Add and manage group members
- Record shared expenses (who paid, who splits)
- Equal-split calculation per expense
- Net balance per person
- Minimum-payment settlement suggestions

## Screens

| Screen | Purpose |
|--------|---------|
| **Home** | Dashboard with metrics and recent activity |
| **Add expense** | Record and manage expenses |
| **Group members** | Add/remove people in the group |
| **Balance summary** | Net balances and who owes whom |

## Quick start

```bash
pip install -e .
streamlit run src/app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

## Documentation

- [Overview](docs/overview.md)
- [Architecture](docs/architecture.md)
- [Screens](docs/screens.md)
- [User guide](docs/user-guide.md)

## Project structure

```
src/
├── app.py                 # Streamlit entry point
├── models.py              # Data models
├── balance.py             # Balance & settlement logic
├── storage.py             # Session state
└── screens/
    ├── home.py
    ├── add_expense.py
    ├── members.py
    └── balance_summary.py
docs/
├── overview.md
├── architecture.md
├── screens.md
└── user-guide.md
```

## License

MIT
