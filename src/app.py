import streamlit as st

import storage
from screens import add_expense, balance_summary, home, members

PAGES = {
    "🏠 Home": home.render,
    "➕ Add expense": add_expense.render,
    "👥 Group members": members.render,
    "⚖️ Balance summary": balance_summary.render,
}

CUSTOM_CSS = """
<style>
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        padding: 1rem;
        border-radius: 0.75rem;
        border: 1px solid #e2e8f0;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }
    [data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }
    .settlement-card {
        padding: 0.75rem 1rem;
        border-radius: 0.5rem;
        background: #fff7ed;
        border-left: 4px solid #f97316;
        margin-bottom: 0.5rem;
    }
</style>
"""


def main() -> None:
    st.set_page_config(
        page_title="Expense Splitter",
        page_icon="💸",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    storage.init_session_state()

    st.sidebar.title("💸 Expense Splitter")
    st.sidebar.markdown("Split bills · Track expenses · Settle up")

    page = st.sidebar.radio("Navigate", list(PAGES.keys()), label_visibility="collapsed")

    st.sidebar.divider()
    member_count = len(storage.member_names())
    expense_count = len(st.session_state.expenses)
    st.sidebar.metric("Members", member_count)
    st.sidebar.metric("Expenses", expense_count)
    st.sidebar.divider()
    st.sidebar.caption("💡 Tip: Add members before recording expenses.")
    st.sidebar.caption("Made for sharing costs with friends.")

    PAGES[page]()


if __name__ == "__main__":
    main()
