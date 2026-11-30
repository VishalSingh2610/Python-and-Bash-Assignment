# Python and Bash Assignment

**Author:** Vishal Singh

## About
This repository contains practical exercises for core Python programming. The assignment covers conditional statements, dictionaries, and basic text-file handling.

## Tasks

### 1. Grade Checker
- File: `Task_1/Grade_Checker.py`
- Accepts marks from the user.
- Checks that marks are between 0 and 100.
- Displays the corresponding grade:
  - 90 and above: A
  - 80 to below 90: B
  - 70 to below 80: C
  - 60 to below 70: D
  - Below 60: Failed (F)

### 2. Student Grades
- File: `Task_2/Student_Grades.py`
- Stores student names and grades in a dictionary.
- Allows the user to add a student.
- Allows the user to update a grade when the student exists.
- Displays all student names and grades.

### 3. Write to a File
- Program: `Task_3/writeToFile.py`
- Text file: `Task_3/sample.txt`
- Opens the text file in `w` mode, reads its existing content, writes additional content, prints the content read, and closes the file.
- **Note:** `r+` requires the file to exist. The program's relative file path must resolve to `sample.txt` when it runs. Use `w` to create/overwrite a file or `a` to append to an existing file if changing the required behaviour.

### 4. Read from a File
- Program: `Task_4/readFromFile.py`
- Text file: `Task_4/python_reading_practice.txt`
- Opens the file in read mode, reads the complete content using `read()`, displays it, and closes the file.

## Concepts Practised
- Variables and user input
- Type conversion with `float()`
- `if`, `elif`, and `else`
- Comparison and logical operators
- Python dictionaries and key-value pairs
- Dictionary membership checks and updates
- File modes and file operations: `open()`, `read()`, `write()`, and `close()`

## Requirements
- Python 3
- No third-party Python packages are required.

## How to Run

Run the following commands from the project root folder:

```bash
python Task_1/Grade_Checker.py
python Task_2/Student_Grades.py
python Task_3/writeToFile.py
python Task_4/readFromFile.py
```

**Important for Tasks 3 and 4:** The programs use file names relative to the current working directory. To run them without changing their code, first change into the matching task folder. For example:

```bash
cd Task_3
python writeToFile.py
```

For Task 4:

```bash
cd ../Task_4
python readFromFile.py
```

## Screenshots and Documentation
Terminal screenshots and task explanations are provided in `Documentation.docx`. Add the screenshots in the marked placeholder areas before submitting.

## GitHub Repository
Add the repository URL here: **https://github.com/VishalSingh2610/Python-and-Bash-Assignment/tree/main/Python_Bash_Assignment**
