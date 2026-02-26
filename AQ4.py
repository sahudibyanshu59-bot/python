def sales_amount(*args, **kwargs):
    total = sum(args)
    print(f"Total sales amount: {total}")
    print("Number of extra information items:", len(kwargs))
    for u, v in kwargs.items():
        print(f"{u}: {v}")

sales_amount(2, 5, 8, name = "Dibyanshu", date = "30/2/0001", location = "under ground")
    