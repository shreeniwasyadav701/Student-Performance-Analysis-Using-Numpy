import numpy as np
import matplotlib.pyplot as plt

# Student names
students = np.array(["A", "B", "C", "D", "E"])

# Marks in two subjects
math_marks = np.array([78, 85, 90, 66, 72])
science_marks = np.array([80, 88, 92, 70, 75])

# Calculate average marks
avg_math = np.mean(math_marks)
avg_science = np.mean(science_marks)

# Store results
subjects = np.array(["Math", "Science"])
average_marks = np.array([avg_math, avg_science])

# Plot bar graph
plt.bar(subjects, average_marks)
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Average Marks of Students")
plt.show()
