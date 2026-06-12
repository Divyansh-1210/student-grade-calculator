# 📊 Student Grade Calculator

A Python console application that takes a student's marks (0–100), validates the input, calculates the letter grade using if-elif-else logic, and displays a personalised encouraging message.

---

## 📋 Project Overview

| Item | Detail |
|---|---|
| **Author** | Divyansh Singh |
| **Week** | Week 2 |
| **Language** | Python 3.8+ |
| **Type** | Console / CLI Application |
| **Concepts used** | `if-elif-else`, `while` loop, `input()`, functions, f-strings, `try/except` |
| **Difficulty** | Beginner |

### Goals & Objectives
- Implement grading logic using `if-elif-else` conditions
- Validate marks input (must be a number between 0 and 100)
- Use a `while` loop to re-prompt on invalid input
- Organise code into reusable functions
- Display personalised encouraging messages per grade

---

## 📝 Grading Scale

| Grade | Marks Range | Label |
|---|---|---|
| A | 90 – 100 | Outstanding |
| B | 80 – 89 | Very Good |
| C | 70 – 79 | Good |
| D | 60 – 69 | Needs Improvement |
| F | 0 – 59 | Fail |

---

## 🗂️ Repository Structure

```
student-grade-calculator/
│
├── grade_calculator.py   # Main program
├── test_cases.txt        # 15 documented test cases
├── README.md             # This file
├── Documentation.docx    # Full offline documentation
├── index.html            # Online documentation page
└── screenshots/
    └── output.png        # Terminal output screenshot
```

---

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.8+ — download from [python.org](https://www.python.org/downloads/)

### Step-by-step

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Divyansh-1210/student-grade-calculator.git
   cd student-grade-calculator
   ```

2. **Run the program:**
   ```bash
   python grade_calculator.py
   ```

No external packages required — only Python built-ins used.

---

## 🚀 Sample Output

```
====================================================
      Student Grade Calculator
      Author: Divyansh Singh
====================================================

  Enter student name: Divyansh Singh
  Enter marks for Divyansh Singh (0-100): 95

====================================================
   RESULT FOR DIVYANSH SINGH
====================================================
   Marks  : 95.0 / 100
   Grade  : A  (Outstanding)
   Status : PASS

   Outstanding! You are absolutely brilliant! Keep shining!
====================================================

  Calculate for another student? (yes / no): no

  Thank you for using the Grade Calculator!
  Good luck with your studies, Divyansh!
```

---

## 🧠 Code Structure — Functions

| Function | Purpose |
|---|---|
| `display_banner()` | Prints the welcome title banner |
| `get_marks(name)` | Validates and returns marks input using a `while` loop |
| `calculate_grade(marks)` | Returns letter grade using `if-elif-else` logic |
| `get_message(grade)` | Returns an encouraging message for the grade |
| `display_result(name, marks, grade, message)` | Prints the formatted result card |
| `ask_continue()` | Asks whether to calculate for another student |
| `main()` | Entry point — orchestrates all functions |

---

## 🔬 Input Validation

The program handles these invalid inputs gracefully:

| Invalid Input | Program Response |
|---|---|
| Empty marks field | Re-prompts: "Marks cannot be empty" |
| Text instead of number | Re-prompts: "Please enter a number" |
| Marks > 100 | Re-prompts: "Marks must be between 0 and 100" |
| Negative marks | Re-prompts: "Marks must be between 0 and 100" |
| Empty name field | Re-prompts: "Name cannot be empty" |

---

## 🧪 Testing

See [`test_cases.txt`](test_cases.txt) for all 15 documented test cases.

**Summary:** 15 tests run — 15 passed — 0 failed ✅

---

## 📸 Screenshot

![Program output](screenshots/output.png)

---

## 📚 What I Learned

1. **`if-elif-else`** — chaining multiple conditions to implement a grading scale
2. **`while` loop** — repeating prompts until valid input is received
3. **`try/except`** — safely converting string input to `float` without crashing
4. **Functions** — splitting logic into single-purpose, reusable blocks
5. **Dictionaries** — storing grade messages as key-value pairs for clean lookup
6. **Input validation** — making programs robust against bad user input

---

## 🗓️ Development Log

| Day | Task | Status |
|---|---|---|
| Day 1 | Understand grading system, create grade rules | ✅ Done |
| Day 2 | Build input system (name + marks) | ✅ Done |
| Day 3 | Implement if-elif-else grading logic | ✅ Done |
| Day 4 | Add validation loop and error handling | ✅ Done |
| Day 5 | Combine all parts, test, document | ✅ Done |

---

## 📄 License

[MIT License](https://opensource.org/licenses/MIT) — free to use and modify.
