student = ["Alice", "Bob", "Charlie", "David", "Eva"]
with open("students.txt", "w") as f:
    for i in student:
        f.write(i + "\n")

print("File 'student.txt' created successfully")
print("Contents of file:")
with open("students.txt", "r") as f:
    for line in f:
        print(line.strip())
        