import streamlit as st 
import mysql.connector
import pandas as pd 
import matplotlib.pyplot as plt


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="studentperf_db"
    )

st.set_page_config(page_title="Student Performance System", layout="wide")
st.title("🎓 Student Performance Management System")

conn = get_connection()
cursor = conn.cursor()

# ---------------- ADD STUDENT ----------------
st.header("➕ Add Student")
name = st.text_input("Name")
age = st.number_input("Age", min_value=1, step=1)
subject = st.text_input("Subject")
marks = st.number_input("Marks", min_value=0, max_value=100)

if st.button("Add Student"):
    query = "INSERT INTO students (name, age, subject, marks) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, age, subject, marks))
    conn.commit()
    st.success("Student added successfully!")

# ---------------- VIEW STUDENTS ----------------
st.header("📋 View Students")
df = pd.read_sql("SELECT * FROM students", conn)

if not df.empty:
    df["Result"] = df["marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
    st.dataframe(df)
else:
    st.info("No records found")

# ---------------- UPDATE MARKS ----------------
st.header("✏️ Update Marks")
student_id = st.number_input("Student ID", min_value=1, step=1)
new_marks = st.number_input("New Marks", min_value=0, max_value=100)

if st.button("Update"):
    cursor.execute(
        "UPDATE students SET marks=%s WHERE id=%s",
        (new_marks, student_id)
    )
    conn.commit()
    st.success("Marks updated!")

# ---------------- DELETE STUDENT ----------------
st.header("🗑 Delete Student")
delete_id = st.number_input("Enter Student ID to Delete", min_value=1, step=1)

if st.button("Delete"):
    cursor.execute("DELETE FROM students WHERE id=%s", (delete_id,))
    conn.commit()
    st.warning("Student record deleted!")

# ---------------- ANALYTICS ----------------
st.header("📊 Performance Analysis")

if not df.empty:
    avg_marks = df["marks"].mean()
    pass_percent = (df["marks"] >= 40).mean() * 100
    top_scorer = df.loc[df["marks"].idxmax()]["name"]

    st.metric("Average Marks", round(avg_marks, 2))
    st.metric("Pass Percentage", f"{round(pass_percent, 2)}%")
    st.metric("Top Scorer", top_scorer)

    # Subject-wise Average
    subject_avg = df.groupby("subject")["marks"].mean()

    st.subheader("📊 Subject vs Average Marks")
    fig1, ax1 = plt.subplots()
    subject_avg.plot(kind="bar", ax=ax1)
    ax1.set_ylabel("Average Marks")
    st.pyplot(fig1)

    # Pass / Fail Pie Chart
    st.subheader("🥧 Pass / Fail Ratio")
    pass_fail = df["Result"].value_counts()

    fig2, ax2 = plt.subplots()
    ax2.pie(pass_fail, labels=pass_fail.index, autopct="%1.1f%%")
    st.pyplot(fig2)

conn.close()
