# User Guide

A step-by-step guide to splitting expenses with the Expense Splitter app.

## 1. Install and run

```bash
cd bill-tracker
pip install -e .
streamlit run src/app.py
```

Your browser opens the app automatically. If not, go to [http://localhost:8501](http://localhost:8501).

## 2. Set up your group

1. Click **Group members** in the sidebar.
2. Remove default members you don't need (optional).
3. Type each friend's name and click **Add member**.

> You need at least **two members** before adding expenses.

## 3. Add expenses

1. Go to **Add expense**.
2. Fill in the form:
   - **Description** — short label (e.g. "Pizza night")
   - **Amount** — total bill amount
   - **Paid by** — who actually paid
   - **Split among** — who should share the cost (select all participants)
   - **Date** — when it happened
3. Click **Add expense**.

Repeat for every shared cost (meals, rides, groceries, etc.).

### Example scenario

| Expense | Amount | Paid by | Split among |
|---------|--------|---------|-------------|
| Dinner | $120 | Alice | Alice, Bob, Charlie |
| Movie tickets | $45 | Bob | Bob, Charlie |
| Snacks | $15 | Charlie | Alice, Bob, Charlie |

## 4. Check balances

1. Open **Balance summary**.
2. Review the **Net balances** table to see each person's position.
3. Read **Who owes whom** for the simplest settlement plan.
4. Use the **Expense breakdown** table to audit individual entries.

## 5. Settle up

Follow the settlement suggestions:

- Each line shows one payment: `Debtor pays Creditor → $amount`
- Make those payments in real life (Venmo, cash, etc.)
- Once settled, everyone's net balance should be near $0.00

## Tips

- **Wrong expense?** Delete it from the list on the Add expense screen.
- **Wrong member?** Remove them on Group members (this also removes their expenses).
- **Start over?** Use **Reset all data** on the Home screen.
- **Data not saved?** Expenses are stored in your browser session only. Refreshing won't lose data, but closing the tab will.

## FAQ

**Can I split unequally?**
Not in this version — every selected member pays an equal share. See [architecture.md](architecture.md) for future extension ideas.

**What currency is used?**
Amounts are displayed with a `$` prefix. The app does not convert currencies.

**Can multiple people pay one expense?**
Each expense has one payer. For split payments, record separate expenses or have one person pay and settle internally.

**Why does removing a member delete expenses?**
Expenses involving that member would become invalid (unknown participant). Delete or edit those expenses first if you want to keep the rest.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Add at least 2 group members" | Go to Group members and add more people |
| Can't add duplicate name | Each member name must be unique |
| Balances don't add up | Check that split_among includes all participants for each expense |
| App won't start | Run `pip install -e .` to install Streamlit and Pandas |
