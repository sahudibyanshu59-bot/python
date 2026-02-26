file = "data.txt"

try:
    with open(file, "r") as f:
        print("File open successfully")
        print("Contents of", file + ":")
        for line in f:
            print(line.strip())

except FileNotFoundError:
    print("Error:File not found")
    