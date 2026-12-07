import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# 1. Custom error (Unit 3)
class WrongRollError(Exception):
    pass


# 2. Parent class (Unit 3)
class Person:
    def __init__(self, name):
        self._name = name  # "_" means private variable

    def info(self):
        return "Name: " + self._name


# 3. Child class - inherits from Person (Unit 3)
class Student(Person):
    def __init__(self, roll, name, attendance_list):
        super().__init__(name)
        self.roll = roll
        self.attendance_list = attendance_list  # list of 1s and 0s

    # Changing parent's info() method (Polymorphism)
    def info(self):
        return f"Roll: {self.roll} | Name: {self._name}"

    def get_percent(self):
        if len(self.attendance_list) == 0:
            return 0
        total_present = sum(self.attendance_list)
        total_classes = len(self.attendance_list)
        percent = (total_present / total_classes) * 100
        return round(percent, 2)


# 4. Recursive function - calls itself to count 1s (Unit 2)
def count_present(days, index):
    if index == len(days):
        return 0
    return days[index] + count_present(days, index + 1)


# 5. Function to create 55 sample rows in CSV (Unit 3 & 4)
def create_sample_file():
    f = open("attendance.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["roll", "name", "subject", "percent"])

    for i in range(1, 56):
        if i % 4 == 0:
            pct = 60.0  # low attendance student
        else:
            pct = 85.0  # good attendance student
        writer.writerow([i, f"Student_{i}", "Python", pct])

    # Add 1 duplicate row and 1 blank row so we can clean them in Unit 4
    writer.writerow([1, "Student_1", "Python", 85.0])
    writer.writerow([56, "Student_56", "Python", ""])
    f.close()
    print("Sample CSV file created with 55+ records!")


# 6. Function for Pandas, NumPy, and 3 Charts (Unit 4)
def run_data_analysis():
    df = pd.read_csv("attendance.csv")

    # Clean duplicate rows and missing values
    df = df.drop_duplicates()
    df["percent"] = pd.to_numeric(df["percent"], errors="coerce")
    avg = df["percent"].mean()
    df["percent"] = df["percent"].fillna(avg)

    # Filter and group
    short_attendance = df[df["percent"] < 75]
    subject_avg = df.groupby("subject")["percent"].mean()

    # NumPy stats
    numbers = df["percent"].to_numpy()
    mean_val = np.mean(numbers)
    median_val = np.median(numbers)

    # Chart 1: Bar chart
    subject_avg.plot(kind="bar")
    plt.title("Average Attendance by Subject")
    plt.savefig("bar_chart.png")
    plt.clf()

    # Chart 2: Histogram
    plt.hist(numbers, bins=5)
    plt.title("Attendance Distribution")
    plt.savefig("histogram.png")
    plt.clf()

    # Chart 3: Line chart
    plt.plot(numbers)
    plt.title("Student Attendance Line")
    plt.savefig("line_chart.png")
    plt.clf()

    # Save short summary to text file
    out = open("report.txt", "w")
    out.write(f"Total Students: {len(df)}\n")
    out.write(f"Below 75% Attendance: {len(short_attendance)}\n")
    out.write(f"Average Attendance: {mean_val:.2f}%\n")
    out.write(f"Median Attendance: {median_val:.2f}%\n")
    out.close()

    print("Charts and report.txt saved!")


# 7. Main Menu Program (Unit 1 & Unit 2)
def main():
    student_dict = {}  # Dictionary: roll -> Student object
    unique_names = set()  # Set: stores names without duplicates
    subjects = ("Python", "Maths", "Physics")  # Tuple: fixed subjects

    while True:
        print("\n--- ATTENDANCE MENU ---")
        print("1. Add Student")
        print("2. Show All (Sorted High to Low)")
        print("3. Show Defaulters (< 75%)")
        print("4. Run CSV & Charts (Unit 4)")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            try:
                roll_text = input("Enter roll number: ")
                if not roll_text.isdigit():
                    raise WrongRollError("Roll number must be digits only!")
                roll = int(roll_text)

                name = input("Enter student name: ")
                print("Subjects:", subjects)
                sub = input("Enter subject: ")

                # Take 5 days attendance using a simple loop
                days = []
                for d in range(1, 6):
                    ans = input(f"Day {d} (1 for Present, 0 for Absent): ")
                    days.append(int(ans))

                s = Student(roll, name, days)
                student_dict[roll] = s
                unique_names.add(name)

                present_days = count_present(days, 0)
                print(f"Saved! {s.info()} | Subject: {sub} | Present: {present_days}/5 | {s.get_percent()}%")

            except WrongRollError as e:
                print("Error:", e)
            except ValueError:
                print("Please enter numbers only!")

        elif choice == "2":
            # Lambda sort from highest % to lowest %
            all_students = list(student_dict.values())
            sorted_list = sorted(all_students, key=lambda x: x.get_percent(), reverse=True)
            for s in sorted_list:
                print(f"{s.info()} -> {s.get_percent()}%")

        elif choice == "3":
            # List comprehension to find students below 75%
            defaulters = [s.info() for s in student_dict.values() if s.get_percent() < 75]
            print("Students below 75%:", defaulters)

        elif choice == "4":
            create_sample_file()
            run_data_analysis()

        elif choice == "5":
            print("Program closed.")
            break

        else:
            print("Wrong choice, try again.")


main()