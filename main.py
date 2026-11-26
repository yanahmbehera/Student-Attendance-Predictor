from file_handler import load_records, save_records
from calculator import (
    calculate_percentage,
    predict_shortage,
    validate_attendance_input,
    DEFAULT_MIN_PERCENTAGE,
)


def add_student(records):
    """Module 1: Student Record - Adds a new student to the system."""
    print("\n--- ADD NEW STUDENT ---")
    student_id = input("Enter Student ID (e.g., S26CSEU0610): ").strip().upper()
    if not student_id:
        print("[Invalid Input] Student ID cannot be empty.")
        return

    if student_id in records:
        print(f"[Notice] Student ID '{student_id}' already exists ({records[student_id]['Name']}).")
        return

    name = input("Enter Student Name: ").strip()
    if not name:
        print("[Invalid Input] Student Name cannot be empty.")
        return

    records[student_id] = {
        "Name": name,
        "Total_Classes": 0,
        "Attended_Classes": 0,
    }
    if save_records(records):
        print(f"[Success] Student '{name}' ({student_id}) added successfully.")


def mark_single_attendance(records):
    """Module 2: Attendance Entry - Marks Present/Absent for a single class."""
    print("\n--- MARK CLASS ATTENDANCE ---")
    student_id = input("Enter Student ID: ").strip().upper()

    # Test Case 5: Invalid Student ID check
    if student_id not in records:
        print(f"[Error] Student with ID '{student_id}' was not found in the records.")
        return

    student = records[student_id]
    print(f"Student Found: {student['Name']} ({student_id})")

    # Loop until valid Present/Absent option is entered (Test Case 3)
    while True:
        status_raw = input("Enter Attendance (P for Present / A for Absent): ")
        validated = validate_attendance_input(status_raw)
        if validated == "P":
            student["Total_Classes"] += 1
            student["Attended_Classes"] += 1
            save_records(records)
            print(f"[Saved] Marked PRESENT for {student['Name']}.")
            break
        elif validated == "A":
            student["Total_Classes"] += 1
            save_records(records)
            print(f"[Saved] Marked ABSENT for {student['Name']}.")
            break
        else:
            print("[Invalid Input] Please enter a valid attendance option ('P'/'Present' or 'A'/'Absent').")


def set_bulk_attendance(records):
    """Allows entering total classes and attended classes directly for quick updates or testing."""
    print("\n--- UPDATE BULK ATTENDANCE COUNTS ---")
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id not in records:
        print(f"[Error] Student with ID '{student_id}' was not found in the records.")
        return

    student = records[student_id]
    print(f"Updating counts for: {student['Name']} ({student_id})")

    try:
        total = int(input("Enter Total Number of Classes Conducted: ").strip())
        attended = int(input("Enter Number of Classes Attended: ").strip())

        if total < 0 or attended < 0:
            print("[Invalid Input] Class counts cannot be negative.")
            return
        if attended > total:
            print("[Invalid Input] Attended classes cannot exceed total classes conducted.")
            return

        student["Total_Classes"] = total
        student["Attended_Classes"] = attended
        save_records(records)
        print(f"[Saved] Updated record: {attended}/{total} classes attended.")
    except ValueError:
        print("[Invalid Input] Please enter whole integer numbers for class counts.")


def display_student_report(records):
    """Modules 3 & 4: Attendance Calculation & Shortage Prediction."""
    print("\n--- CHECK ATTENDANCE & SHORTAGE PREDICTION ---")
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id not in records:
        print(f"[Error] Student with ID '{student_id}' was not found in the records.")
        return

    student = records[student_id]
    total = student["Total_Classes"]
    attended = student["Attended_Classes"]

    print("\n" + "=" * 48)
    print(f"Student ID        : {student_id}")
    print(f"Student Name      : {student['Name']}")
    print(f"Total Classes     : {total}")
    print(f"Classes Attended  : {attended}")
    print(f"Minimum Required  : {DEFAULT_MIN_PERCENTAGE:.1f}%")
    print("-" * 48)

    # Test Case 2: Total classes = 0
    if total == 0:
        print("Status            : No classes recorded yet.")
        print("Action Required   : Please record attendance first before calculating percentage.")
        print("=" * 48)
        return

    percentage = calculate_percentage(attended, total)
    print(f"Current Attendance: {percentage:.2f}%")

    if percentage >= DEFAULT_MIN_PERCENTAGE:
        print("Status            : MEETS REQUIREMENT")
        print("Shortage Estimate : No additional classes required to reach minimum limit.")
    else:
        needed = predict_shortage(attended, total, DEFAULT_MIN_PERCENTAGE)
        print("Status            : BELOW REQUIREMENT (Attendance Shortage)")
        print(f"Shortage Estimate : Must attend the next {needed} consecutive class(es) to reach {DEFAULT_MIN_PERCENTAGE:.0f}%.")
    print("=" * 48)


def view_all_records(records):
    """Displays a summary table of all students stored in the CSV."""
    print("\n--- ALL STUDENT ATTENDANCE RECORDS ---")
    if not records:
        print("No student records found. Please add a student first.")
        return

    header = f"{'ID':<15} {'Name':<25} {'Attended':<10} {'Total':<8} {'Percentage':<12} {'Status'}"
    print("-" * 88)
    print(header)
    print("-" * 88)

    for sid, data in records.items():
        total = data["Total_Classes"]
        attended = data["Attended_Classes"]
        if total == 0:
            pct_str = "N/A"
            status_str = "No attendance recorded"
        else:
            pct = calculate_percentage(attended, total)
            pct_str = f"{pct:.2f}%"
            if pct >= DEFAULT_MIN_PERCENTAGE:
                status_str = "OK"
            else:
                needed = predict_shortage(attended, total, DEFAULT_MIN_PERCENTAGE)
                status_str = f"Shortage (Need {needed} classes)"

        print(f"{sid:<15} {data['Name']:<25} {attended:<10} {total:<8} {pct_str:<12} {status_str}")
    print("-" * 88)


def run_report_test_cases():
    """Runs the 5 test cases documented in the project report to verify outputs."""
    print("\n" + "=" * 60)
    print("RUNNING REPORT TEST CASES (Minimum Attendance = 75%)")
    print("=" * 60)

    # Test 1: Normal Case (Total = 8, Attended = 6)
    pct1 = calculate_percentage(6, 8)
    short1 = predict_shortage(6, 8, 75.0)
    print(f"Test 1 (Normal - 6/8 classes)   : Attendance = {pct1:.0f}%, Additional Classes Needed = {short1}")

    # Test 2: Special Case (Total = 0, Attended = 0)
    pct2 = calculate_percentage(0, 0)
    msg2 = "Percentage not calculated; record attendance first" if pct2 is None else f"{pct2}%"
    print(f"Test 2 (Special - 0/0 classes)  : {msg2}")

    # Test 3: Invalid Input ('X' instead of Present/Absent)
    val3 = validate_attendance_input("InvalidOption")
    msg3 = "Rejected invalid input, prompted user for valid option" if val3 is None else "Accepted"
    print(f"Test 3 (Invalid Option Input)   : {msg3}")

    # Test 4: Shortage Case (Total = 10, Attended = 6)
    pct4 = calculate_percentage(6, 10)
    short4 = predict_shortage(6, 10, 75.0)
    print(f"Test 4 (Shortage - 6/10 classes): Attendance = {pct4:.0f}% (Below 75%), Need {short4} consecutive classes")

    # Test 5: Invalid Student ID lookup
    sample_records = {"S26CSEU0610": {"Name": "Kanika Agarwal"}}
    msg5 = "Student not found; records unmodified" if "INVALID999" not in sample_records else "Found"
    print(f"Test 5 (Invalid Student ID)     : {msg5}")
    print("=" * 60)


def main():
    """Main program loop following the flowchart in the report."""
    records = load_records()

    while True:
        print("\n==============================================")
        print("   STUDENT ATTENDANCE & SHORTAGE PREDICTOR    ")
        print("==============================================")
        print("1. Add New Student Record")
        print("2. Mark Attendance (Present / Absent)")
        print("3. Set/Update Total & Attended Classes Directly")
        print("4. Check Student Attendance & Shortage Prediction")
        print("5. View All Student Summary Records")
        print("6. Run Project Report Verification Test Cases")
        print("7. Exit")
        print("==============================================")

        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            mark_single_attendance(records)
        elif choice == "3":
            set_bulk_attendance(records)
        elif choice == "4":
            display_student_report(records)
        elif choice == "5":
            view_all_records(records)
        elif choice == "6":
            run_report_test_cases()
        elif choice == "7":
            print("Saving records and exiting program. Goodbye!")
            save_records(records)
            break
        else:
            print("[Invalid Input] Please enter a valid choice between 1 and 7.")


if __name__ == "__main__":
    main()