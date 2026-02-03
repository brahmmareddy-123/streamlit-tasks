import streamlit as st
import mysql.connector
import pandas as pd

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="billing_db"
    )

st.set_page_config(page_title="Inventory Management", layout="wide")
st.title("📦 Inventory Management System")

conn = get_connection()
cursor = conn.cursor()

# ---------------- ADD PRODUCT ----------------
st.header("➕ Add Product")

name = st.text_input("Product Name")
price = st.number_input("Price", min_value=0.0)
stock = st.number_input("Stock", min_value=0, step=1)

if st.button("Add Product"):
    cursor.execute(
        "INSERT INTO products (name, price, stock) VALUES (%s,%s,%s)",
        (name, price, stock)
    )
    conn.commit()
    st.success("Product added successfully!")

# ---------------- VIEW PRODUCTS ----------------
st.header("📋 Product List")

df = pd.read_sql("SELECT * FROM products", conn)
st.dataframe(df)

conn.close()
