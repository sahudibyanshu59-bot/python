import sys
total = 0
for i in sys.argv[1:]:
    try:
        total += float(i)
    except ValueError:
        print(f"Error: Invalid input '{i}'. please enter only numbers.")
        sys.exit(1)
print("Sum of numbers: ",total)