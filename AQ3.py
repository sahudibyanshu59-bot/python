nums = list(map(int, input("Enter integers: ").split()))
a, b, *ends = nums
print(f"First number: {a}")
print(f"Second number: {b}")
print(f"Remaining numbers: {ends}")
a, b = b, a
print(f"After swaping: First: {a}, Second: {b}")
print("sum of the remaining numbers: ", sum(ends) if ends else 0)
print("Unpacking example: ")
a1, *middle, b1 = nums
print(f"First: {a1}")
print(f"Middle: {middle}")
print(f"Last: {b1}")