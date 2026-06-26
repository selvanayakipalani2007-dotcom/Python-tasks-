# Data Science Program - Student Marks Analysis

marks = [85, 72, 90, 68, 95]

# Average
average = sum(marks) / len(marks)

# Highest and Lowest
highest = max(marks)
lowest = min(marks)

# Display Results
print("Student Marks:", marks)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

# Above Average Marks
print("\nMarks Above Average:")
for mark in marks:
    if mark > average:
        print(mark)