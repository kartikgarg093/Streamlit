import streamlit as st
st.title("Calculator")
num1=st.number_input("Enter First Number")
num2=st.number_input("Enter Second Number")
operation=st.selectbox("Select Operation",["+","*","/","-","^","%"])
if operation=="+":
    result=num1+num2
if st.button("Calculate"):
    if operation=="+":
        result=num1+num2
    elif operation=="*":
        result=num1*num2
    elif operation=="/":
        result=num1/num2
    elif operation=="^":
        result=num1**num2
    elif operation=="%":
        result=num1%num2
    elif operation=="-":
        result=num1-num2
    else:
        st.error("Sorry!!")
        result=None
    if result is not None:
        st.success(result)
    else:
        st.error("!! Enter a valid operation")