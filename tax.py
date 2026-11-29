import streamlit as st
def tax_calculator(income):
    try:
        income = float(income)
        if income < 0:
            return(f"Please Enter a valid positive number")
        if income <= 300000:
            tax = 0 
            total_tax = 0
            return(f"Your total tax on your this year income is: {total_tax}")
        elif income <= 700000:
            taxable_income = (income - 300000)
            total_tax = taxable_income * 0.05
            return(f"Your total tax on your this year income is: {total_tax}")
        elif income <= 1500000:
            taxable_income = (income - 700000)
            total_tax = (taxable_income * 0.1) + 400000 * 0.05
            return(f"Your total tax on your this year income is: {total_tax}")
        else:
            taxable_income = (income - 1500000)
            total_tax = (taxable_income) * 0.2 + (400000 * 0.05 + 800000 * 0.1)
            return(f"Your total income on your this year income is: {total_tax}")
    except ValueError:
        return(" please enter a valid input ( positive number )")
st.title("💰 Income Tax Calculator")

user_input = st.text_input("Please Enter your this year total income:")

if st.button("Calculate Tax"):
    if user_input:
        tax = tax_calculator(user_input)
        st.success(tax)
    else:
        st.warning("Please enter Your Yearly Income first.")
