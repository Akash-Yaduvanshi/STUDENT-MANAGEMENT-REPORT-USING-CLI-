# Student Report Manager

This is a simple Python project to manage student records and their reports.
It helps users add students, store reports, and view them easily.

All data is saved in a JSON file, so information is not lost after closing the program.

---

## Features

- Add new students using ID and name
- Add reports for students
- View all reports of a student
- Display list of all students
- Save data permanently in a file

---

## Technologies Used

- Python
- JSON (for data storage)
- File Handling

---

## How This Project Works

1. The program loads data from `students.json` file.
2. A menu is shown to the user.
3. User selects an option:
   - Add Student
   - Add Report
   - View Reports
   - List Students
   - Exit
4. Based on the choice, the program performs the action.
5. All changes are saved automatically.

---

## File Used

- students.json  
  This file stores all student data in JSON format.

Example:

{
  "101": {
    "name": "Rahul",
    "reports": ["Good", "Excellent"]
  }
}

---

## How to Run the Program

1. Make sure Python is installed.
2. Open terminal or command prompt.
3. Go to project folder.
4. Run:

   python main.py

   (Replace main.py with your file name if different)

---

## Learning Concepts Used

This project uses:

- Functions
- Dictionary
- List
- File Handling
- JSON
- Exception Handling
- Loops
- User Input

---

## Author

Akash Kumar

---

## Purpose

This project is made for learning Python basics and practicing file handling and data management.
It is useful for beginners to understand how real applications store data.
