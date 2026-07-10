import streamlit as st

import storage


def render() -> None:
    st.title("👥 Group Members")
    members = storage.member_names()
    st.markdown(f"Manage the **{len(members)}** people in your expense-sharing group.")

    with st.form("add_member_form", clear_on_submit=True):
        new_name = st.text_input("Member name", placeholder="Enter a name")
        submitted = st.form_submit_button(
            "➕ Add member", type="primary", use_container_width=True
        )

    if submitted:
        if storage.add_member(new_name):
            st.success(f"Added **{new_name.strip()}** to the group.")
            st.rerun()
        else:
            st.error("Enter a unique, non-empty name.")

    st.divider()
    st.subheader("Current members")

    if not members:
        st.warning("No members yet. Add someone above.")
        return

    for member in members:
        with st.container(border=True):
            cols = st.columns([4, 1])
            expense_count = sum(
                1
                for e in st.session_state.expenses
                if e.paid_by == member or member in e.split_among
            )
            cols[0].markdown(
                f"**{member[0].upper()}** · **{member}**  \n"
                f"Involved in {expense_count} expense{'s' if expense_count != 1 else ''}"
            )
            if cols[1].button("✖️", key=f"rm_{member}", help="Remove member"):
                storage.remove_member(member)
                st.rerun()
