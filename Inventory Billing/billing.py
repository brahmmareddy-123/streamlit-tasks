import streamlit as st
import mysql.connector
import pandas as pd
from datetime import date

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="billing_db"
    )

st.set_page_config(page_title="Billing System", layout="wide")
st.title("🧾 Billing System")

conn = get_connection()
cursor = conn.cursor()

if "cart" not in st.session_state:
    st.session_state.cart = []

products_df = pd.read_sql("SELECT * FROM products", conn)

# ---------------- ADD TO CART ----------------
st.header("🛒 Add to Cart")

product = st.selectbox("Product", products_df["name"])
qty = st.number_input("Quantity", min_value=1, step=1)

if st.button("Add"):
    p = products_df[products_df["name"] == product].iloc[0]
    st.session_state.cart.append({
        "id": int(p["id"]),
        "name": product,
        "price": float(p["price"]),
        "qty": int(qty)
    })
    st.success("Added to cart")

# ---------------- CART ----------------
st.header("🛍 Cart")

if st.session_state.cart:
    cart_df = pd.DataFrame(st.session_state.cart)
    cart_df["Total"] = cart_df["price"] * cart_df["qty"]
    st.dataframe(cart_df)

    total_amount = cart_df["Total"].sum()
    st.metric("Total Bill Amount", f"₹ {total_amount}")

    if st.button("Generate Bill"):
        cursor.execute(
            "INSERT INTO bills (bill_date, total_amount) VALUES (%s,%s)",
            (date.today(), total_amount)
        )
        bill_id = cursor.lastrowid

        for item in st.session_state.cart:
            cursor.execute(
                "INSERT INTO bill_items (bill_id, product_id, quantity) VALUES (%s,%s,%s)",
                (bill_id, item["id"], item["qty"])
            )
            cursor.execute(
                "UPDATE products SET stock = stock - %s WHERE id = %s",
                (item["qty"], item["id"])
            )

        conn.commit()
        st.success(f"Bill #{bill_id} generated successfully!")
        st.session_state.cart = []

conn.close()
