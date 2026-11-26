# Student Attendance & Shortage Predictor

## Overview
The **Student Attendance & Shortage Predictor** is a Python-based application designed to manage student attendance records, calculate attendance percentages, and predict the number of consecutive classes a student needs to attend to reach the minimum attendance requirement.

The application uses a menu-driven interface and stores student records using CSV file handling.

## Features

- **Add Student Records:** Add new students using their Student ID and name.
- **Mark Attendance:** Mark students as Present or Absent for individual classes.
- **Update Attendance:** Manually update total classes conducted and classes attended.
- **Attendance Calculation:** Calculate attendance percentage automatically.
- **Shortage Prediction:** Predict how many consecutive classes a student needs to attend to reach the required attendance percentage.
- **View Student Records:** Display attendance summaries for all registered students.
- **Input Validation:** Handle invalid inputs, student IDs, and attendance entries.
- **Data Storage:** Store and retrieve student records using CSV files.
- **Test Cases:** Run predefined test cases to verify the functionality of the program.

## Attendance Requirement

The default minimum attendance requirement is:

**75%**

The program calculates attendance using:

\[
\text{Attendance Percentage} =
\frac{\text{Classes Attended}}{\text{Total Classes}} \times 100
\]

If a student is below the required percentage, the program predicts the number of consecutive classes they must attend to reach the minimum requirement.

## Technologies Used

- Python 3
- CSV Module
- File Handling
- Modular Programming
- Input Validation

## Project Structure

```text
Student-Attendance-Predictor/
│
├── main.py
├── calculator.py
├── file_handler.py
└── README.md
```

### File Description

| File | Description |
|---|---|
| `main.py` | Contains the main program, menu, and attendance management functions. |
| `calculator.py` | Handles attendance percentage calculations, shortage predictions, and attendance input validation. |
| `file_handler.py` | Handles loading and saving student records using CSV files. |
| `README.md` | Contains project documentation and instructions. |

## How to Run

### Prerequisites

Make sure Python 3 is installed on your system.

### Steps

1. Download or clone this repository.
2. Open the project folder in a terminal.
3. Run the following command:

```bash
python main.py
```

The application will display a menu with the available operations.

## Menu Options

The application provides the following options:

1. Add New Student Record
2. Mark Attendance (Present / Absent)
3. Set/Update Total & Attended Classes Directly
4. Check Student Attendance & Shortage Prediction
5. View All Student Summary Records
6. Run Project Report Verification Test Cases
7. Exit

## Data Storage

Student attendance records are stored in a CSV file named:

```text
attendance_records.csv
```

The file stores the following information:

- Student ID
- Student Name
- Total Classes
- Attended Classes

The application automatically initializes the CSV file if it does not already exist.

## Validation & Error Handling

The program includes validation for:

- Empty student IDs
- Empty student names
- Duplicate student IDs
- Invalid attendance inputs
- Invalid numerical inputs
- Negative attendance counts
- Attended classes exceeding total classes
- Students who do not exist in the records
- Empty attendance records

## Testing

The application includes predefined verification test cases covering:

- Normal attendance calculation
- Zero total classes
- Invalid attendance input
- Attendance shortage prediction
- Invalid student ID lookup

## Contributors

Add your team members' names here.

---

*Developed as a Python programming project.*
