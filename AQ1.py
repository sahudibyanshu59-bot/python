x, y, z = map(int, input("Enter 3 numbers: ").split(","))
print(f"Before {x}, {y}, {z}")
y, z = z, y
print(f"After {x}, {y}, {z}")