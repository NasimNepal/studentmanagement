import streamlit as st

st.title("STUDENT MANAGEMENT SYSTEM")

name=st.text_input("Student name")
student_class=st.number_input("Student class")
age=st.number_input("Age")
address=st.text_input("Address")


if st.button("add student"):
    
    st.success(" student add sucessfully!!")


st.header("Student Details")

st.write("Student Name:", name)
st.write("Student Age:", age)
st.write("Student Class:", student_class)