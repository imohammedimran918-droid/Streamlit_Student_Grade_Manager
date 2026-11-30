🎓 Student Grade Manager

A simple and interactive Student Grade Manager application built using Python and Streamlit. This application allows users to add student details, enter marks, automatically calculate grades, and view class performance statistics.

🚀 Project Overview

The Student Grade Manager is a beginner-friendly Python project developed as part of my Social Eagle AI learning program (Week 1 – Day 4).

The application converts a basic Python student grading program into a web-based interface using Streamlit.

✨ Features

- Add Students: Enter student names and marks.
- Automatic Grade Calculation: Assign grades based on student marks.
- Student Records: Display all added students in a table.
- Session State Management: Preserve student records during Streamlit reruns.
- Class Average: Calculate the average marks of all students.
- Highest Marks: Display the highest marks scored.
- Lowest Marks: Display the lowest marks scored.
- Input Validation: Restrict marks between 0 and 100.

📊 Grading System

Marks| Grade
90–100| A
80–89| B
70–79| C
60–69| D
0–59| E

🛠️ Technologies Used

- Python
- Streamlit
- VS Code
- Git & GitHub

📁 Project Structure

Student-Grade-Manager/
│
├── grade_app.py
├── requirements.txt
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project folder

cd Student-Grade-Manager

3. Create a virtual environment

python -m venv .venv

4. Activate the virtual environment

For Windows PowerShell:

.\.venv\Scripts\Activate.ps1

5. Install dependencies

pip install -r requirements.txt

6. Run the application

streamlit run grade_app.py

The application will open in your browser at:

http://localhost:8501

📦 Requirements

Create a "requirements.txt" file containing:

streamlit

🧠 Key Learning Outcomes

Through this project, I learned:

- Building interactive web applications using Streamlit.
- Managing application data using "st.session_state".
- Implementing Python functions for grade calculation.
- Handling user inputs and validation.
- Displaying student records and calculating statistics.
- Creating and managing Python virtual environments.

🔮 Future Improvements

- Store student records permanently using SQLite.
- Add student search and update functionality.
- Export student reports to Excel and PDF.
- Add student performance charts.
- Implement student login and authentication.

👨‍💻 Author

Developed as part of my Python and AI learning journey.

Project: Student Grade Manager
Learning Program: Social Eagle AI – Week 1, Day 4

---

⭐ If you find this project useful, feel free to explore the repository!
