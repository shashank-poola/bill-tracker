import streamlit as st

import storage


def render() -> None:
    st.title("🏠 Expense Splitter")
    st.markdown(
        "Split bills among friends, track shared expenses, "
        "and see exactly **who owes whom** — fair, fast, and simple."
    )

    members = storage.member_names()
    expenses = st.session_state.expenses

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("👥 Group members", len(members))
    col2.metric("🧾 Total expenses", len(expenses))
    total = sum(e.amount for e in expenses)
    col3.metric("💰 Total spent", f"${total:,.2f}")
    avg = total / len(expenses) if expenses else 0
    col4.metric("📊 Avg per expense", f"${avg:,.2f}")

    st.divider()

    st.subheader("🚀 Quick start")
    st.caption("Follow these steps to settle up with your group.")
    q1, q2, q3 = st.columns(3)
    with q1:
        st.markdown("**1. Group members**  \nAdd or remove people in your group.")
    with q2:
        st.markdown("**2. Add expense**  \nRecord who paid and who shares the cost.")
    with q3:
        st.markdown("**3. Balance summary**  \nView balances and settlement suggestions.")

    if expenses:
        st.subheader("🕐 Recent expenses")
        for expense in reversed(expenses[-5:]):
            participants = ", ".join(expense.split_among)
            with st.container(border=True):
                st.markdown(
                    f"**{expense.description}** — `${expense.amount:,.2f}`  \n"
                    f"Paid by **{expense.paid_by}** · Split among {participants}"
                )
    else:
        st.info("No expenses yet. Head to **➕ Add expense** to get started.")

    st.divider()
    if st.button("🗑️ Reset all data", type="secondary"):
        storage.clear_all()
        st.rerun()
