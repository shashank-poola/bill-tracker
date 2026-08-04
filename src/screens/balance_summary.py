import pandas as pd
import streamlit as st

import storage
from balance import compute_net_balances, compute_settlements, expense_summary


def render() -> None:
    st.title("⚖️ Balance Summary")
    st.markdown("See net balances and the simplest way to settle up — fewer payments, clearer totals.")

    members = storage.member_names()
    expenses = st.session_state.expenses

    if not members:
        st.warning("Add group members first.")
        return

    if not expenses:
        st.info("No expenses yet. Add some expenses to see balances.")
        return

    balances = compute_net_balances(members, expenses)
    settlements = compute_settlements(balances)
    summary = expense_summary(expenses)

    total_spent = sum(e.amount for e in expenses)
    owed_count = sum(1 for b in balances.values() if b < -0.01)
    m1, m2, m3 = st.columns(3)
    m1.metric("💰 Total spent", f"${total_spent:,.2f}")
    m2.metric("🔄 Settlements needed", len(settlements))
    m3.metric("📉 Members who owe", owed_count)

    st.divider()
    st.subheader("Net balances")
    st.caption("Positive = others owe you · Negative = you owe others")

    status_icons = {"Owed": "🟢", "Owes": "🔴", "Settled": "⚪"}

    balance_rows = []
    for name in members:
        net = balances[name]
        if net > 0.01:
            status = "Owed"
        elif net < -0.01:
            status = "Owes"
        else:
            status = "Settled"
        balance_rows.append(
            {
                "Member": name,
                "Total paid": f"${summary['paid'][name]:,.2f}",
                "Total share": f"${summary['owed'][name]:,.2f}",
                "Net balance": f"${net:+,.2f}",
                "Status": f"{status_icons[status]} {status}",
            }
        )

    st.dataframe(pd.DataFrame(balance_rows), use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("💸 Who owes whom")

    if not settlements:
        st.success("Everyone is settled up! No payments needed. 🎉")
    else:
        for debtor, creditor, amount in settlements:
            st.markdown(
                f'<div class="settlement-card">'
                f"<strong>{debtor}</strong> pays <strong>{creditor}</strong> "
                f"→ <strong>${amount:,.2f}</strong></div>",
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("📊 Expense breakdown")

    breakdown_rows = []
    for expense in expenses:
        breakdown_rows.append(
            {
                "Date": expense.expense_date,
                "Description": expense.description,
                "Amount": f"${expense.amount:,.2f}",
                "Paid by": expense.paid_by,
                "Split among": ", ".join(expense.split_among),
                "Per person": f"${expense.share_per_person:,.2f}",
            }
        )

    st.dataframe(
        pd.DataFrame(breakdown_rows), use_container_width=True, hide_index=True
    )
