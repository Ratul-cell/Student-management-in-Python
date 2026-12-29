# Student Management System

A simple **Student Management System** built with Python. This project allows users to manage student records through a command-line interface (CLI). It supports adding, updating, deleting, searching, and displaying student information.

Student records are stored in a JSON file, allowing data to persist even after the program is closed.

## Features

- **Add Students:** Add new student records with ID, name, department, and grade.
- **Update Students:** Modify existing student information, including student ID, name, department, and grade.
- **Delete Students:** Remove student records using their unique ID.
- **Search Students:** Find a student's information using their ID.
- **Display Students:** View all registered student records.
- **Data Persistence:** Automatically save and load student records using a JSON file.
- **Error Handling:** Handle common file-related errors and invalid JSON data.

## Technologies Used

- **Python 3**
- **JSON** – For storing and managing student records.
- **Dictionary** – For organizing student information.
- **Tuples** – For storing individual student details.
- **File Handling** – For reading and writing student records.

## Project Structure

```text
Student-Management-System/
│
├── main.py
├── students.json
└── README.md
```

*Note: `students.json` is automatically created when student records are saved.*

## How to Run

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Student-Management-System
```

### 3. Run the Program

```bash
python main.py
```

**Requirements:** Python 3.x. No external libraries are required.

## How It Works

When the program starts, it loads previously saved student records from `students.json`.

Users can then select an operation from the main menu:

1. Add Students
2. Update Students
3. Delete Students
4. Search Students
5. Show Students
6. Exit

Any changes to student records are automatically saved to the JSON file.

## Learning Objectives

This project helped me practice and understand:

- Python functions and conditional statements.
- Dictionaries and tuples.
- Tuple unpacking and immutability.
- File handling using `open()`.
- JSON serialization and deserialization.
- Exception handling using `try-except`.
- Building a menu-driven command-line application.

## Future Improvements

- Add input validation for student grades.
- Implement a graphical user interface (GUI).
- Add student record sorting.
- Implement user authentication.
- Improve data validation and error handling.

---

**Author:** Saiyedur Rahman Ratul

**Field of Study:** Computer Science and Engineering

**Language:** Python
