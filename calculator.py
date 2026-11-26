import math

DEFAULT_MIN_PERCENTAGE = 75.0


def calculate_percentage(attended, total):
    """
    Calculates attendance percentage.
    Returns None if total classes is 0 to prevent ZeroDivisionError.
    """
    if total <= 0:
        return None
    return (attended / total) * 100.0


def predict_shortage(attended, total, min_percentage=DEFAULT_MIN_PERCENTAGE):
    """
    Calculates the number of consecutive future classes needed to reach
    min_percentage.
    Formula: ((attended + x) / (total + x)) * 100 >= min_percentage
    """
    if total <= 0:
        return 0

    current_pct = calculate_percentage(attended, total)
    if current_pct >= min_percentage:
        return 0

    req_ratio = min_percentage / 100.0
    # Solving for x: x >= (req_ratio * total - attended) / (1 - req_ratio)
    numerator = (req_ratio * total) - attended
    denominator = 1.0 - req_ratio

    if denominator <= 0:
        return 0

    needed = math.ceil(numerator / denominator)
    return max(0, needed)


def validate_attendance_input(status_input):
    """
    Validates whether the attendance input represents Present or Absent.
    Returns 'P' for Present, 'A' for Absent, or None if invalid.
    """
    cleaned = status_input.strip().upper()
    if cleaned in ("P", "PRESENT", "1", "YES", "Y"):
        return "P"
    elif cleaned in ("A", "ABSENT", "0", "NO", "N"):
        return "A"
    return None