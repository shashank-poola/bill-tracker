from datetime import date

import streamlit as st

import storage
from models import Expense


def render() -> None:
    st.title("➕ Add Expense")
    st.markdown("Record a shared expense and choose who should split the cost.")

    members = storage.member_names()
    if len(members) < 2:
        st.error("Add at least 2 group members before recording expenses.")
        return

    with st.form("add_expense_form", clear_on_submit=True):
        description = st.text_input(
            "Description", placeholder="Dinner, Uber, groceries…"
        )
        col_amount, col_date = st.columns(2)
        with col_amount:
            amount = st.number_input(
                "Amount ($)", min_value=0.01, step=0.01, format="%.2f"
            )
        with col_date:
            expense_date = st.date_input("Date", value=date.today())
        paid_by = st.selectbox("Paid by", members)
        split_among = st.multiselect(
            "Split among",
            members,
            default=members,
            help="Select everyone who should share this expense.",
        )

        submitted = st.form_submit_button("✅ Add expense", type="primary", use_container_width=True)

    if submitted:
        if not description.strip():
            st.error("Please enter a description.")
            return
        if not split_among:
            st.error("Select at least one person to split the expense.")
            return

        expense = Expense(
            description=description.strip(),
            amount=amount,
            paid_by=paid_by,
            split_among=split_among,
            expense_date=expense_date,
        )
        storage.add_expense(expense)
        share = expense.share_per_person
        st.success(
            f"Added **{expense.description}** (${amount:,.2f}). "
            f"Each person owes **${share:,.2f}**."
        )
        st.rerun()

    st.divider()
    st.subheader(f"📋 All expenses ({len(expenses)})")

    expenses = st.session_state.expenses
    if not expenses:
        st.info("No expenses recorded yet.")
        return

    for expense in reversed(expenses):
        with st.container(border=True):
            cols = st.columns([4, 1])
            cols[0].markdown(
                f"**{expense.description}** — ${expense.amount:,.2f}  \n"
                f"Paid by **{expense.paid_by}** on {expense.expense_date}  \n"
                f"Split: {', '.join(expense.split_among)} "
                f"(${expense.share_per_person:,.2f} each)"
            )
            if cols[1].button("🗑️", key=f"del_{expense.id}", help="Delete expense"):
                storage.remove_expense(expense.id)
                st.rerun()
