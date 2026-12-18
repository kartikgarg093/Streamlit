import streamlit as st
import pandas as pd

st.title("Student Performance Analysis")
df=pd.read_csv(r"C:\Users\karti\OneDrive\Desktop\PycharmProjects\PythonProject2\student_performance.csv")
st.dataframe(df)
if df is not None:
    st.subheader("Dataset Information")
    st.write("Number of rows: ",df.shape[0])
    st.write("Number of Columns: ",df.shape[1])
    st.write("Information: ",df.info())
    st.subheader("Statistical Information")
    st.write(df.describe())
    st.subheader("Distribution of Student Performance")
    st.bar_chart(df,x="Study_Hours",y="Marks")
    st.line_chart(df,x="Study_Hours",y="Marks")
else:
    st.error("Please enter a valid dataset")