import csv
import os
import tempfile

# Try saving in the same folder as the Python script first
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PRIMARY_PATH = os.path.join(SCRIPT_DIR, "attendance_records.csv")
FALLBACK_PATH = os.path.join(tempfile.gettempdir(), "attendance_records.csv")


def get_writable_csv_path():
    """Returns a writable file path for attendance_records.csv."""
    try:
        # Test if the script directory is writable
        test_file = os.path.join(SCRIPT_DIR, ".write_test")
        with open(test_file, "w") as f:
            f.write("test")
        os.remove(test_file)
        return PRIMARY_PATH
    except OSError:
        # Fallback to system temp directory if script directory is read-only
        return FALLBACK_PATH


CSV_FILE = get_writable_csv_path()
FIELDNAMES = ["Student_ID", "Name", "Total_Classes", "Attended_Classes"]

def initialize_csv():
    """Checks if the CSV file exists; if not, creates it with headers."""
    try:
        if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
            with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
                writer.writeheader()
    except OSError as e:
        print(f"[Error] Could not initialize CSV file: {e}")


def load_records():
    """Reads student attendance records from the CSV into a dictionary."""
    initialize_csv()
    records = {}
    try:
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    student_id = row["Student_ID"].strip().upper()
                    records[student_id] = {
                        "Name": row["Name"].strip(),
                        "Total_Classes": int(row["Total_Classes"]),
                        "Attended_Classes": int(row["Attended_Classes"]),
                    }
                except (KeyError, ValueError):
                    # Skip corrupted rows gracefully
                    continue
    except FileNotFoundError:
        initialize_csv()
    except Exception as e:
        print(f"[Error] Failed to read records: {e}")
    return records


def save_records(records):
    """Writes the updated dictionary of student records back to the CSV file."""
    try:
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            for student_id, data in records.items():
                writer.writerow({
                    "Student_ID": student_id,
                    "Name": data["Name"],
                    "Total_Classes": data["Total_Classes"],
                    "Attended_Classes": data["Attended_Classes"],
                })
        return True
    except Exception as e:
        print(f"[Error] Failed to save records: {e}")
        return False