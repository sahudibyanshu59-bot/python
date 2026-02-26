import time, random
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print("Time taken:",end - start,"seconds")
        return result
    return wrapper

@timer
def demo():
    t = int(random.uniform(1, 3))
    print("Sleepint for:", t)
    time.sleep(t)

demo()