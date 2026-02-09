import json
import os

DATA_FILE = 'students.json'

def load_data():
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        return {}
    except json.JSONDecodeError:
        print("File is corrupted. Starting empty.")
        return {}
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}

def save_data(data):
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Error saving data: {e}")

def add_student(data):
    student_id = input("Enter student ID: ").strip()

    if student_id in data:
        print("Student already exists.")
        return

    name = input("Enter student name: ").strip()

    data[student_id] = {
        'name': name,
        'reports': []
    }

    save_data(data)
    print("Student added successfully.")

def add_report(data):
    student_id = input("Enter student ID: ").strip()

    if student_id not in data:
        print("Student not found.")
        return

    report = input("Enter report: ").strip()

    data[student_id]['reports'].append(report)

    save_data(data)
    print("Report added.")

def view_reports(data):
    student_id = input("Enter student ID: ").strip()

    if student_id not in data:
        print("Student not found.")
        return

    student = data[student_id]

    print(f"\nReports for {student['name']}:")

    if not student['reports']:
        print("No reports.")
    else:
        for i, report in enumerate(student['reports'], 1):
            print(f"{i}. {report}")

def list_students(data):
    if not data:
        print("No students found.")
        return

    print("\nStudents List:")

    for student_id, info in data.items():
        print(f"ID: {student_id}, Name: {info['name']}")

def main():
    data = load_data()

    while True:

        print("\n--- Student Report Manager ---")
        print("1. Add Student")
        print("2. Add Report")
        print("3. View Reports")
        print("4. List Students")
        print("5. Exit")

        choice = input("Choose (1-5): ").strip()

        if choice == '1':
            add_student(data)

        elif choice == '2':
            add_report(data)

        elif choice == '3':
            view_reports(data)

        elif choice == '4':
            list_students(data)

        elif choice == '5':
            print("Exit Program")
            break

        else:
            print("Wrong choice")

if __name__ == '__main__':
    main()
