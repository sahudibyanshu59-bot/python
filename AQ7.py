import random
def stream():
    while True:
        yield random.uniform(20.0, 30.0)
    
res = stream()
for _ in range(10):
    print(next(res))