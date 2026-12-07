# Smart Student Attendance Tracker

A menu-driven Python program to record student attendance, find students with low attendance (below 75%), clean messy attendance data, and visualize it with charts.

This is my **Capstone Project** for *Programming for Problem Solving Using Python (CSE101)* at **K.R. Mangalam University**.

## Author

| | |
|---|---|
| **Name** | Atharva Vats |
| **Roll Number** | 2601730093 |
| **Course & Year** | B.Tech CSE (AI/ML) - 1st Year |
| **University** | K.R. Mangalam University |

## Features

- Add students with a roll number, name, and 5 days of attendance (1 = present, 0 = absent)
- Show all students sorted by attendance percentage (highest to lowest)
- Show defaulters with attendance below 75%
- Generate a sample `data.csv`, clean it with Pandas, and create charts and a summary file
- Handles wrong input with clear error messages instead of crashing

## Menu Options

```
1. Add student
2. Show all (sorted)
3. Show low (<75%)
4. Make CSV & charts
5. Exit
```

| Option | What it does |
|---|---|
| 1 | Takes roll number (digits only), name, and attendance for 5 days. Shows days present out of 5 and the percentage. |
| 2 | Prints all students sorted by percentage in descending order. |
| 3 | Prints only the students whose attendance is below 75%. |
| 4 | Creates `data.csv` (55 students, plus one duplicate row and one missing value), cleans the data, then saves 3 charts and `notes.txt`. |
| 5 | Exits the program. |

## Concepts and Libraries Used

- **Classes and custom exceptions** - `Student` class and `RollError`
- **Recursion** - `total_present()` counts the days present
- **Dictionary** - stores students using the roll number as the key
- **List comprehension** - finds students below 75%
- **Lambda function** - used as the sorting key
- **CSV file handling** - `csv` module and `notes.txt` file writing
- **Pandas** - removes duplicates, converts values to numbers, fills missing data with the mean
- **NumPy** - calculates the mean attendance
- **Matplotlib** - bar chart, histogram, and line chart

## Requirements

- Python 3.8 or higher
- pandas
- numpy
- matplotlib

Install the libraries with:

```bash
pip install pandas numpy matplotlib
```

## How to Run

1. Save the code as `attendance_tracker.py`
2. Open a terminal in the same folder
3. Run:

```bash
python attendance_tracker.py
```

## Output Files (created by option 4)

| File | Description |
|---|---|
| `data.csv` | Sample attendance data (with a duplicate row and a missing value) |
| `c1.png` | Bar chart of attendance for the first 10 students |
| `c2.png` | Histogram of attendance percentages |
| `c3.png` | Line chart of attendance percentages |
| `notes.txt` | Summary: total students, number below 75%, and mean percentage |

## Real-World Use

Teachers and small institutions can use this approach to track attendance quickly, spot defaulters early, clean messy records, and see attendance trends without checking paper registers by hand.

## Future Improvements

- Support more than 5 days of attendance
- Store data in a database instead of memory
- Add a simple graphical interface

## Project Report

The full capstone report is included in this repository (`Capstone_Project_Report_Atharva_Vats.pdf`).
