with open("file.txt", "w") as f:
    f.write("python is great\nIt makes coding simple")
lines = 0
words = 0
charecters = 0
with open("file.txt", "r") as f:
    for i in f:
        lines += 1
        words += len(i.split())
        charecters += len(i)

print("Number of lines:",lines)
print("Number of words:",words)
print("Number of charecters:",charecters)
