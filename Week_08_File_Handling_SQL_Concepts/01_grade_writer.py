"""
TASK: 01 Grade Writer

# Purpose is to write a grade uploading program for csv files
Ask the user for student names and ages, with a keyword to stop.
Writes all entries to a .txt file and .csv file separately

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import csv

def main():
    studentrecords = []
    while True:
        name = input("Enter student name or type 'done' to finish: ").strip()
        if name.lower() == 'done':
            break
        age = input("Enter student age: ").strip()
        studentrecords.append((name, age))
        print(f"Added record: {name}, {age}")
    with open("students.txt", "w") as txt_file:
        txt_file.write("Student Records\n")
        for name, age in studentrecords:
            txt_file.write(f"{name}, {age}\n")
    with open("students.csv", "w", newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Name", "Age"])
        writer.writerows(studentrecords)
    print(f"\nSuccessfully wrote {len(studentrecords)} records to students.txt and students.csv")

if __name__ == "__main__":
    main()