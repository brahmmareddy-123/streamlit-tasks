import streamlit as st
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="complaint_db"
    )

st.set_page_config("Complaint Portal", layout="centered")
st.title("📝 Online Complaint Portal")

name = st.text_input("Name")
email = st.text_input("Email")
catogory = st.selectbox("Catogory", ["Technical", "Billing", "Service", "Other"])
description = st.text_area("Complaint Description")

if st.button("Submit Complaint"):
    if name and email and description:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO complaints (name, email, catogory, description) VALUES (%s,%s,%s,%s)",
            (name, email, catogory, description)
        )
        conn.commit()
        st.success("✅ Complaint submitted successfully!")
        conn.close()
    else:
        st.error("❌ Please fill all fields")
