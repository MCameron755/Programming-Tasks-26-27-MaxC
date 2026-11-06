"""
TASK: 04 Student Grades Table

# Use a dictionary of lists e.g
grades = {
  "Alice": [80, 85, 90],
  "Ben": [70, 60, 75]
}
Add:
- Function to compute class averages
- Function to add student
- Function to remove student

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

grades = {
    "Alice": [80, 85, 90],
    "Ben": [70, 60, 75]
}

def compute_class_average(grades):
    if not grades:
        print("No students in the class.")
        return {}

    avgs = {}
    for student, scores in grades.items():
        if scores:
            avgs[student] = sum(scores) / len(scores)
        else:
            avgs[student] = 0
    return avgs

def add_student(grades, name, scores):
    if name in grades:
        print(f"Student {name} already exists.")
    else:
        grades[name] = scores
        print(f"Student {name} added.")

def remove_student(grades, name):
    if name in grades:
        del grades[name]
        print(f"Student {name} removed.")
    else:
        print(f"Student {name} does not exist.")