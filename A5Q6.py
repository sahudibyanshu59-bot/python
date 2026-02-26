#a
from datetime import datetime
import os
file = "diary.txt"
if os.path.exists(file):
    print("File already exits")
else:
    entry = input("Enter your diary entry: ")
    with open(file, "w") as f:
        date = datetime.now().strftime("%d-%m-%y")
        f.write(date+"\n")
        f.write(entry)
    print("Diary entry save successfully")

#b
try:
    with open("diary.txt", "r") as f:
        print("reading diary.txt:\n")
        print(f.read())
except FileNotFoundError:
    print("File not found, please check the name.")