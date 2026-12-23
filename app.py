import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="Expense Tracker", page_icon="💰")
st.title("💰 Expense Tracker")

FILE = "expenses.csv"

# File lekapothe create chey
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Date", "Category", "Note", "Amount"])
    df.to_csv(FILE, index=False)

df = pd.read_csv(FILE)

menu = st.sidebar.selectbox("Menu", ["Dashboard", "Add Expense", "View Expenses"])

# --- ADD EXPENSE ---
if menu == "Add Expense":
    st.subheader("➕ Add Expense")
    exp_date = st.date_input("Date", date.today())
    category = st.selectbox("Category", ["Food", "Travel", "College", "Shopping", "Recharge", "Others"])
    note = st.text_input("Note (Ex: Biryani, Bus Ticket)")
    amount = st.number_input("Amount ₹", min_value=1, step=10)

    if st.button("Add Expense"):
        if note == "":
            st.warning("Note pettu ra!")
        else:
            new_row = pd.DataFrame([[exp_date, category, note, amount]], columns=["Date", "Category", "Note", "Amount"])
            df = pd.concat([df, new_row], ignore_index=True)
            df.to_csv(FILE, index=False)
            st.success("Added ra! ✅")
            st.rerun()

# --- DASHBOARD ---
elif menu == "Dashboard":
    st.subheader("📊 Dashboard")
    if len(df) == 0:
        st.info("Inka expenses levu. Add Expense lo add chey!")
    else:
        total = df["Amount"].sum()
        today_total = df[df["Date"] == str(date.today())]["Amount"].sum()
        col1, col2 = st.columns(2)
        col1.metric("Total Kharchu", f"₹ {total}")
        col2.metric("Today Kharchu", f"₹ {today_total}")

        st.divider()
        st.write("**Category Wise Kharchu**")
        st.bar_chart(df.groupby("Category")["Amount"].sum())

        st.write("**Recent Expenses**")
        st.dataframe(df.tail(5), use_container_width=True)

# --- VIEW EXPENSES ---
elif menu == "View Expenses":
    st.subheader("📋 All Expenses")
    if len(df) == 0:
        st.info("Inka expenses levu!")
    else:
        st.dataframe(df, use_container_width=True)

        st.subheader("🗑️ Delete Expense")
        to_delete = st.selectbox("Edi delete cheyali?", df["Note"] + " - ₹" + df["Amount"].astype(str))
        if st.button("Delete"):
            idx = df[df["Note"] + " - ₹" + df["Amount"].astype(str) == to_delete].index[0]
            df = df.drop(idx)
            df.to_csv(FILE, index=False)
            st.success("Delete ayipoyindhi!")
            st.rerun()
            