import streamlit as st
import pandas as pd
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="complaint_db"
    )

st.set_page_config("Admin Panel", layout="wide")
st.title("🛠 Admin Complaint Dashboard")

menu = st.sidebar.selectbox("Menu", ["View Complaints", "Search Complaint"])

conn = get_connection()

# ---------------- VIEW ALL ----------------
if menu == "View Complaints":
    df = pd.read_sql("SELECT * FROM complaints", conn)
    
    for _, row in df.iterrows():
        with st.expander(f"Complaint ID: {row['id']} | Status: {row['status']}"):
            st.write("Name:", row["name"])
            st.write("Email:", row["email"])
            st.write("Catogory:", row["catogory"])
            st.write("Description:", row["description"])

            new_status = st.selectbox(
                "Update Status",
                ["Open", "In Progress", "Closed"],
                index=["Open","In Progress","Closed"].index(row["status"]),
                key=row["id"]
            )

            if st.button("Update", key=f"btn{row['id']}"):
                cursor = conn.cursor()
                cursor.execute(
                    "UPDATE complaints SET status=%s WHERE id=%s",
                    (new_status, row["id"])
                )
                conn.commit()
                st.success("Status updated")

# ---------------- SEARCH ----------------
if menu == "Search Complaint":
    cid = st.number_input("Enter Complaint ID", step=1)
    if st.button("Search"):
        df = pd.read_sql("SELECT * FROM complaints WHERE id=%s", conn, params=(cid,))
        if not df.empty:
            st.dataframe(df)
        else:
            st.error("Complaint not found")

conn.close()
