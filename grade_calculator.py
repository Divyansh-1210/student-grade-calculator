# ============================================================
# Student Grade Calculator
# Author  : Divyansh Singh
# Date    : 2026-06-12
# Version : 1.0
#
# Description:
#   Takes a student's name and marks (0-100), validates the
#   input, calculates the grade using if-elif-else logic, and
#   displays a personalised result with an encouraging message.
#   Supports multiple students in a single session.
#
# Grading Scale:
#   A  : 90 - 100  (Outstanding)
#   B  : 80 -  89  (Very Good)
#   C  : 70 -  79  (Good)
#   D  : 60 -  69  (Needs Improvement)
#   F  :  0 -  59  (Fail)
# ============================================================

import sys
import io

# Ensure UTF-8 output on Windows terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stdin  = io.TextIOWrapper(sys.stdin.buffer,  encoding="utf-8", errors="replace")


# ── Function 1: Display Banner ────────────────────────────────
def display_banner():
    """Print the decorative program banner."""
    print()
    print("=" * 52)
    print("      Student Grade Calculator")
    print("      Author: Divyansh Singh")
    print("=" * 52)
    print()


# ── Function 2: Get Validated Marks ──────────────────────────
def get_marks(student_name: str) -> float:
    """
    Prompt the user to enter marks and validate the input.
    Keeps re-prompting until a valid number between 0-100 is given.

    Args:
        student_name (str): Name of the student (used in prompts).

    Returns:
        float: A valid marks value between 0.0 and 100.0.
    """
    while True:
        marks_input = input(f"  Enter marks for {student_name} (0-100): ").strip()

        # Check the input is not empty
        if not marks_input:
            print("  [!] Marks cannot be empty. Please try again.\n")
            continue

        # Check the input is a valid number
        try:
            marks = float(marks_input)
        except ValueError:
            print("  [!] Invalid input. Please enter a number (e.g. 85 or 76.5).\n")
            continue

        # Check the number is within the valid range
        if marks < 0 or marks > 100:
            print("  [!] Marks must be between 0 and 100. Please try again.\n")
            continue

        # All checks passed
        return marks


# ── Function 3: Calculate Grade ───────────────────────────────
def calculate_grade(marks: float) -> str:
    """
    Return the letter grade for the given marks.

    Grading scale:
        A : 90 - 100
        B : 80 -  89
        C : 70 -  79
        D : 60 -  69
        F :  0 -  59

    Args:
        marks (float): Validated marks between 0 and 100.

    Returns:
        str: One of 'A', 'B', 'C', 'D', or 'F'.
    """
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


# ── Function 4: Get Encouraging Message ──────────────────────
def get_message(grade: str) -> str:
    """
    Return a personalised encouraging message for the given grade.

    Args:
        grade (str): Letter grade ('A', 'B', 'C', 'D', or 'F').

    Returns:
        str: An encouraging message string.
    """
    messages = {
        "A": "Outstanding! You are absolutely brilliant! Keep shining!",
        "B": "Very Good! Great effort — you are almost at the top!",
        "C": "Good work! A little more focus and you will excel!",
        "D": "You passed! Believe in yourself and push a bit harder!",
        "F": "Don't give up! Every expert was once a beginner. Try again!",
    }
    return messages[grade]


# ── Function 5: Display Result ────────────────────────────────
def display_result(name: str, marks: float, grade: str, message: str):
    """
    Print a neatly formatted result card for the student.

    Args:
        name    (str):   Student name.
        marks   (float): Validated marks.
        grade   (str):   Calculated letter grade.
        message (str):   Encouraging message.
    """
    # Grade label descriptions
    labels = {
        "A": "Outstanding",
        "B": "Very Good",
        "C": "Good",
        "D": "Needs Improvement",
        "F": "Fail",
    }

    print()
    print("=" * 52)
    print(f"   RESULT FOR {name.upper()}")
    print("=" * 52)
    print(f"   Marks  : {marks:.1f} / 100")
    print(f"   Grade  : {grade}  ({labels[grade]})")
    print(f"   Status : {'PASS' if grade != 'F' else 'FAIL'}")
    print()
    print(f"   {message}")
    print("=" * 52)
    print()


# ── Function 6: Ask To Continue ──────────────────────────────
def ask_continue() -> bool:
    """
    Ask the user whether they want to calculate for another student.

    Returns:
        bool: True if the user wants to continue, False otherwise.
    """
    while True:
        choice = input("  Calculate for another student? (yes / no): ").strip().lower()
        if choice in ("yes", "y"):
            print()
            return True
        elif choice in ("no", "n"):
            return False
        else:
            print("  [!] Please type 'yes' or 'no'.\n")


# ── Main Program ──────────────────────────────────────────────
def main():
    """Entry point — runs the Student Grade Calculator."""
    display_banner()

    while True:
        # Get student name
        name = input("  Enter student name: ").strip()
        if not name:
            print("  [!] Name cannot be empty.\n")
            continue

        # Get validated marks (uses while loop inside)
        marks = get_marks(name)

        # Calculate grade and message
        grade   = calculate_grade(marks)
        message = get_message(grade)

        # Display result
        display_result(name, marks, grade, message)

        # Ask whether to continue
        if not ask_continue():
            break

    # Goodbye message
    print()
    print("  Thank you for using the Grade Calculator!")
    print("  Good luck with your studies, Divyansh!")
    print()


# ── Entry Guard ───────────────────────────────────────────────
if __name__ == "__main__":
    main()
