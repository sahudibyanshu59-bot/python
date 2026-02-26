while True:
    nums = input("Enter operation(add/sub/mul/div  num1 num2) or exit: ").strip()
    if nums == "exit":
        print("program terminated")
        break
    op, a, b = nums.split()
    a, b = float(a), float(b)
    if op == "add":
        print(f"Result: {a + b}")
    elif op == "sub":
        print(f"Result: {a - b}")
    elif op == "mul":
        print(f"Result: {a * b}")
    elif op == "div":
        print("Error: divison by zero" if b == 0 else f"Result: {a / b}")
    else:
        print("invalid operation")