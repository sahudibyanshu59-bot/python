with open("file1.txt", "w") as f:
    f.write("Hello Python World!")

with open("file1.txt", "r") as f:
    first_10 = f.read(10)
    print("First 10 charecter is:",first_10)
    f.seek(0)
    full = f.read()
    print("Full contents after seek():",full)