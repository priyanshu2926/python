import streamlit as st
# x = st.radio('Are You a Student',
#             options={"Yes", "No"})
#
# if x == "Yes":
#     st.write("Student")
# else:
#     st.write("Not Student")
st.title("Loan Aprooval Application")

name = st.text_input("Enter your name")
age = st.number_input("Enter a Age")

st.write(name)
if age < 18:
    st.write("Not Eligible")
else:
    st.write("Eligible")

st.button('Check')