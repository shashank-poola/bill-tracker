import streamlit as st

import storage
from screens import add_expense, balance_summary, home, members

PAGES = {
    "Home": home.render,
    "Add expense": add_expense.render,
    "Group members": members.render,
    "Balance summary": balance_summary.render,
}


def main() -> None:
    st.set_page_config(
        page_title="Expense Splitter",
        page_icon="💸",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    storage.init_session_state()

    st.sidebar.title("Expense Splitter")
    st.sidebar.markdown("Split bills · Track expenses · Settle up")

    page = st.sidebar.radio("Navigate", list(PAGES.keys()), label_visibility="collapsed")

    st.sidebar.divider()
    st.sidebar.caption(
        f"{len(storage.member_names())} members · "
        f"{len(st.session_state.expenses)} expenses"
    )

    PAGES[page]()


if __name__ == "__main__":
    main()
