# 📚 Student Record Management System (Python)

## Overview

The **Student Record Management System** is a menu-driven Python application that uses **file handling** to store and manage student records. Each student's information is stored in a separate text file using their **Roll Number** as the filename, making it easy to search, update, and delete records.

This project was developed to practice the fundamentals of **Python File Handling**, the **`os` module**, and basic CRUD (Create, Read, Update, Delete) operations.

---

# ✨ Features

* ➕ Add a new student record
* 🔍 Search a student record using Roll Number
* ✏️ Update an existing student record
* 🗑️ Delete a student record
* 📁 Store student records as text files
* ✅ Prevent duplicate Roll Numbers

---

# 🛠️ Technologies Used

* Python 3
* File Handling
* `os` Module
* Text Files (`.txt`)

---

# 📂 Project Structure

```text
Student_Record_Management_System/
│
├── heart.py                  # Main Python program
│
├── Student_Records/
│   ├── Student.txt           # Stores all student records
│   ├── 101.txt               # Individual student record, as we add the student records the files will get added automatically
│   ├── 102.txt
│   └── ...
│
└── README.md
```

---

# 📄 Student Record Format

Each student record is stored as:

```text
Name: Student_1
Age: 17
Roll No: 101
Course: Software Developer
```

# 📋 Menu

When the program starts, the following menu is displayed:

```text
1. Add Student Record
2. Search Student Record
3. Update Student Record
4. Delete Student Record
5. Exit
```

---

# ⚙️ Functionalities

## 1. Add Student Record

* Accepts:

  * Student Name
  * Age
  * Roll Number
  * Course
* Checks whether the Roll Number already exists.
* Creates a new file named with the student's Roll Number.
* Saves the student's details.

---

## 2. Search Student Record

* Searches using the Roll Number.
* Displays the student's details if the record exists.
* Displays an error message if the record is not found.

---

## 3. Update Student Record

* Finds the student using the Roll Number.
* Updates the student's information.
* Saves the updated record.

---

## 4. Delete Student Record

* Deletes the student's file using the Roll Number.
* Displays a confirmation message after successful deletion.

---

# ▶️ How to Run

1. Install Python 3.
2. Create a folder named **Student_Records** in the project directory.
3. Save the Python file (e.g., `heart.py`).
4. Open a terminal in the project folder.
5. Run:

```bash
python heart.py
```

---

# 📚 Python Concepts Used

* Variables
* User Input
* Conditional Statements (`if`, `elif`, `else`)
* Loops (`while`)
* Functions
* File Handling

  * `open()`
  * `read()`
  * `write()`
  * `append()`
* Context Manager (`with open()`)
* `os` Module

  * `os.path.exists()`
  * `os.remove()`

---

# 🚀 Future Improvements

* View all student records
* Update individual fields (Name, Age, Course)
* Delete a specific field
* Exception handling (`try`/`except`)
* Password-protected login
* Object-Oriented Programming (OOP)
* Store records using CSV or JSON
* Database integration using SQLite or MySQL
* Graphical User Interface (Tkinter or PyQt)

---

# 🎯 Learning Outcomes

This project helps in understanding:

* Python File Handling
* CRUD Operations
* Working with the `os` module
* Managing files and directories
* Building menu-driven console applications
* Organizing data using text files

---

Python Beginner Project – Student Record Management System

---

# 📄 License

This project is created for educational and learning purposes. Feel free to use, modify, and improve it for your own learning.
