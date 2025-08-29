import streamlit as st
import pandas as pd
from io import BytesIO

# Page setup
st.set_page_config(page_title="Expense Calculator", page_icon="💰", layout="wide")

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state["expenses"] = []

# Sidebar - App navigation
st.sidebar.title("💰 Expense Calculator")
st.sidebar.markdown("Manage and track your expenses with ease.")
st.sidebar.divider()
st.sidebar.info("👉 Use the form to add expenses.\n👉 View reports in the dashboard.\n👉 Export data anytime.")

# Main Title
st.title("📊 Expense Dashboard")
st.write("A professional expense calculator with tracking, summaries, and export options.")

# --- Input Form ---
st.subheader("➕ Add a New Expense")
with st.form("expense_form", clear_on_submit=True):
    col1, col2, col3 = st.columns([1.2, 1, 1])
    with col1:
        date = st.date_input("Date")
        description = st.text_input("Description")
    with col2:
        category = st.selectbox("Category", ["Food", "Transport", "Utilities", "Entertainment", "Other"])
    with col3:
        amount = st.number_input("Amount (PKR)", min_value=0, step=1, format="%d")

    submitted = st.form_submit_button("✅ Add Expense")

    if submitted and description and amount > 0:
        st.session_state["expenses"].append(
            {"Date": date, "Description": description, "Category": category, "Amount": int(amount)}
        )
        st.success("Expense added successfully!")

# --- Expense Records ---
if st.session_state["expenses"]:
    df = pd.DataFrame(st.session_state["expenses"])

    st.divider()
    st.subheader("📋 Expense Records")
    st.dataframe(df, use_container_width=True, height=300)

    # Summary Row
    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("📈 Summary by Category")
        summary = df.groupby("Category")["Amount"].sum().reset_index()
        st.bar_chart(summary.set_index("Category"))
    with col2:
        st.subheader("💵 Total Expenses")
        total = df["Amount"].sum()
        st.metric(label="Total Spent", value=f"PKR {total:,}")

    # Export Options
    st.divider()
    st.subheader("📂 Export Data")

    # CSV Export
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download as CSV",
        data=csv,
        file_name="expenses.csv",
        mime="text/csv",
    )

    # Excel Export
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False, sheet_name="Expenses")
    excel_data = output.getvalue()

    st.download_button(
        label="⬇️ Download as Excel",
        data=excel_data,
        file_name="expenses.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

else:
    st.info("No expenses added yet. Use the form above to add one.")
