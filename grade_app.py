
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

# Function to calculate grade (same as Day 2)
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Initialize student records using session_state
if "students" not in st.session_state:
    st.session_state.students = []


# Application title
st.title("🎓 Student Grade Manager")
st.write("Add students and manage their academic performance.")

st.divider()


# Student entry form
st.subheader("Add New Student")

with st.form("add_student"):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Student Marks",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:

        if not name.strip():
            st.error("Student name cannot be empty.")

        else:
            student = {
                "Name": name.strip(),
                "Mark": int(mark),
                "Grade": get_grade(int(mark))
            }

            st.session_state.students.append(student)

            st.success(f"{name.strip()} added successfully!")


# Display student results
st.divider()
st.subheader("Student Results")

if st.session_state.students:

    # Display student table
    st.table(st.session_state.students)

    # Calculate class statistics
    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display metrics
    st.subheader("Class Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Class Average", f"{average:.1f}")
    col2.metric("Highest Mark", highest)
    col3.metric("Lowest Mark", lowest)

else:
    st.info("No student records available. Add your first student.")
