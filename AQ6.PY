def filter(sales, thres):
    for i in sales:
        if i >= thres:
            yield i

sales = [250, 800, 450, 1200, 600]
thres = 500
print("High sales:")
for x in filter(sales, thres):
    print(x)