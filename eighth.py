import time
from functools import wraps
def time_it(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Function '{func.__name__}' took {end-start:.4f} seconds to complete.")
        return result
    return wrapper
@time_it
def add_numbers(a, b):
    time.sleep(1)
    return a + b
add_numbers(3, 4)

