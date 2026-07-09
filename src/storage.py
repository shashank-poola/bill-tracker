import streamlit as st

from models import Expense, Member

DEFAULT_MEMBERS = ["Alice", "Bob", "Charlie"]


def init_session_state() -> None:
    if "members" not in st.session_state:
        st.session_state.members = [Member(name=n) for n in DEFAULT_MEMBERS]
    if "expenses" not in st.session_state:
        st.session_state.expenses: list[Expense] = []


def member_names() -> list[str]:
    return [m.name for m in st.session_state.members]


def add_member(name: str) -> bool:
    name = name.strip()
    if not name:
        return False
    if name in member_names():
        return False
    st.session_state.members.append(Member(name=name))
    return True


def remove_member(name: str) -> None:
    st.session_state.members = [
        m for m in st.session_state.members if m.name != name
    ]
    st.session_state.expenses = [
        e
        for e in st.session_state.expenses
        if e.paid_by != name and name not in e.split_among
    ]


def add_expense(expense: Expense) -> None:
    st.session_state.expenses.append(expense)


def remove_expense(expense_id: str) -> None:
    st.session_state.expenses = [
        e for e in st.session_state.expenses if e.id != expense_id
    ]


def clear_all() -> None:
    st.session_state.members = [Member(name=n) for n in DEFAULT_MEMBERS]
    st.session_state.expenses = []
