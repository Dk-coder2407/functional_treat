# Student Marks Analysis

# 1. Data Input & Initialization
marks = [21, 35, 39, 45, 50, 55, 60, 62, 65, 68,
         70, 72, 75, 76, 78, 80, 82, 85, 92, 98]

# 2. Basic Analysis Using Built-in Functions

total_students = len(marks)
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

passed = sum(1 for mark in marks if mark >= 40)
failed = sum(1 for mark in marks if mark < 40)

exact_100 = marks.count(100)

pass_percentage = (passed / total_students) * 100


# 3. Advanced Built-in Function Usage

ascending = sorted(marks)
descending = sorted(marks, reverse=True)

second_highest = ascending[-2]
second_lowest = ascending[1]

all_passed = all(mark >= 40 for mark in marks)
any_failed = any(mark < 40 for mark in marks)


# 4. Optional: Check a Mark Using input() and in
search_mark = int(input("Enter a mark to search: "))

if search_mark in marks:
    search_result = f"{search_mark} exists in the list."
else:
    search_result = f"{search_mark} does not exist in the list."


# 5. Bonus Task - Grade Distribution

grade_A = sum(1 for mark in marks if mark >= 90)
grade_B = sum(1 for mark in marks if 80 <= mark <= 89)
grade_C = sum(1 for mark in marks if 70 <= mark <= 79)
grade_D = sum(1 for mark in marks if 60 <= mark <= 69)
grade_E = sum(1 for mark in marks if 40 <= mark <= 59)
grade_F = sum(1 for mark in marks if mark < 40)


# Output
print("\n========== STUDENT MARKS ANALYSIS ==========")

print("Total Students:", total_students)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", average)
print("Passed:", passed)
print("Failed:", failed)
print("Pass Percentage:", f"{pass_percentage:.1f}%")
print("Students Scored Exactly 100:", exact_100)

print("\nSorted Marks (Ascending):", ascending)
print("Sorted Marks (Descending):", descending)

print("Second Highest Marks:", second_highest)
print("Second Lowest Marks:", second_lowest)

print("All Students Passed:", all_passed)
print("Any Student Failed:", any_failed)

print("\nSearch Result:", search_result)

print("\n---------- GRADE DISTRIBUTION ----------")
print("Grade A (90-100):", grade_A, "Students")
print("Grade B (80-89):", grade_B, "Students")
print("Grade C (70-79):", grade_C, "Students")
print("Grade D (60-69):", grade_D, "Students")
print("Grade E (40-59):", grade_E, "Students")
print("Grade F (<40):", grade_F, "Students")

print("==========================================")