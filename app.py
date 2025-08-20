import streamlit as st
import matplotlib.pyplot as plt

# Title
st.title("📊 Shop Annual Profit & Loss Calculator")

st.write("Fill in the details below to calculate your shop's annual financial performance.")

# Input Section
st.header("📝 Input Annual Income & Expenses")

income = st.number_input("Annual Income (₹)", min_value=0, step=1000)

st.subheader("Expenses")
rent = st.number_input("Annual Rent (₹)", min_value=0, step=500)
electricity = st.number_input("Electricity Bill (₹)", min_value=0, step=500)
travel = st.number_input("Travel Expenses (₹)", min_value=0, step=500)
shop_tax = st.number_input("Shop Tax (₹)", min_value=0, step=500)
salaries = st.number_input("Employees Salaries (₹)", min_value=0, step=500)

# Calculate
total_expenses = rent + electricity + travel + shop_tax + salaries
profit_or_loss = income - total_expenses

# Output
st.header("📌 Results")

st.write(f"**Total Income:** ₹{income:,}")
st.write(f"**Total Expenses:** ₹{total_expenses:,}")

if profit_or_loss > 0:
    status = "Profit"
    color = "green"
elif profit_or_loss < 0:
    status = "Loss"
    color = "red"
else:
    status = "Neutral (No Profit, No Loss)"
    color = "blue"

st.subheader(f"💰 Final Result: {status}")
st.markdown(f"<h3 style='color:{color}'>Annual {status}: ₹{profit_or_loss:,}</h3>", unsafe_allow_html=True)

# Graph
fig, ax = plt.subplots()
bars = ax.bar(["Income", "Expenses"], [income, total_expenses], color=["green", "red"])
ax.set_ylabel("Amount (₹)")
ax.set_title("Annual Income vs Expenses")

# Show profit/loss bar
if profit_or_loss != 0:
    ax.bar(["Profit/Loss"], [profit_or_loss], color=color)
else:
    ax.bar(["Profit/Loss"], [0], color="blue")

st.pyplot(fig)
