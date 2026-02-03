import streamlit as st
import pandas as pd
import mysql.connector
from datetime import date

# ---------------- DB CONNECTION ----------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="attendance_db"
    )

conn = get_connection()
cursor = conn.cursor()

st.set_page_config(page_title="Student Attendance & Marks Portal", layout="wide")
st.title("🎓 Student Attendance & Marks Portal")

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN ----------------
if not st.session_state.logged_in:
    st.subheader("🔐 Login")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user == "Brahmma" and pwd == "654321":
            st.session_state.logged_in = True
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid credentials")

# ---------------- ADD STUDENT ----------------
st.header("➕ Add Student")

with st.form("add_student"):
    roll = st.text_input("Roll No")
    name = st.text_input("Name")
    cls = st.selectbox("Class", ["S1", "S2", "S3", "S4"])
    submitted = st.form_submit_button("Add Student")

    if submitted:
        cursor.execute(
            "INSERT INTO student (roll_no, name, class) VALUES (%s,%s,%s)",
            (roll, name, cls)
        )
        conn.commit()
        st.success("Student added successfully")

# ---------------- FETCH STUDENTS ----------------
students_df = pd.read_sql("SELECT * FROM student", conn)

# ---------------- MARK ATTENDANCE ----------------
st.header("🗓 Mark Attendance")

if not students_df.empty:
    student = st.selectbox(
        "Select Student",
        students_df["name"]
    )

    status = st.radio("Attendance Status", ["Present", "Absent"])

    if st.button("Mark Attendance"):
        sid = students_df[students_df["name"] == student]["id"].values[0]
        cursor.execute(
            "INSERT INTO attendance (student_id, date, status) VALUES (%s,%s,%s)",
            (int(sid), date.today(), status)
        )
        conn.commit()
        st.success("Attendance marked")

# ---------------- ADD MARKS ----------------
st.header("📝 Add Marks")

if not students_df.empty:
    student_m = st.selectbox("Student", students_df["name"], key="marks")
    subject = st.selectbox("Subject", ["Maths", "Science", "English"])
    marks = st.number_input("Marks", 0, 100)

    if st.button("Save Marks"):
        sid = students_df[students_df["name"] == student_m]["id"].values[0]
        cursor.execute(
            "INSERT INTO marks (student_id, subject, marks) VALUES (%s,%s,%s)",
            (int(sid), subject, marks)
        )
        conn.commit()
        st.success("Marks saved")

# ---------------- REPORTS ----------------
st.header("📊 Reports")

attendance_df = pd.read_sql("""
SELECT s.name, a.date, a.status
FROM attendance a
JOIN student s ON s.id = a.student_id
""", conn)

marks_df = pd.read_sql("""
SELECT s.name, m.subject, m.marks
FROM marks m
JOIN student s ON s.id = m.student_id
""", conn)

if not attendance_df.empty:
    st.subheader("Attendance History")
    st.dataframe(attendance_df)

    total = attendance_df.groupby("name")["status"].count()
    present = attendance_df[attendance_df["status"] == "Present"].groupby("name")["status"].count()
    attendance_percent = (present / total * 100).fillna(0)

    st.subheader("Attendance Percentage")
    st.dataframe(attendance_percent.reset_index(name="Attendance %"))

if not marks_df.empty:
    st.subheader("Marks & Result")
    marks_df["Result"] = marks_df["marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
    st.dataframe(marks_df)

conn.close()
