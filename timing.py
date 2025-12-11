import time
from functools import wraps

def timing_func(func):
    @wraps(func)
    def wrapper():
        start = time.time()
        func()
        stop = time.time()
        return stop - start  # 返回耗时
    return wrapper

@timing_func
def test_list_append():
    lst = []
    for i in range(0, 100000):
        lst.append(i)
    return lst  # 确保操作不被优化

@timing_func
def test_list_compre():
    lst = [i for i in range(0, 100000)]
    return lst

a = test_list_append()
c = test_list_compre()

print("test list append time:", a)
print("test list comprehension time:", c)
print("append/compre:", round(a / max(c, 1e-9), 3))  # 防止除零