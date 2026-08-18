import time
from functools import wraps


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_time = time.perf_counter() - start_time
        print(f"Час виконання: {elapsed_time:.6f} секунд")
        return result

    return wrapper


@measure_time
def get_even_numbers_0_to_100000():
    return list(range(0, 100001, 2))


print("Обчислення парних чисел від 0 до 100000...")
even_numbers = get_even_numbers_0_to_100000()
print(f"Знайдено {len(even_numbers)} парних чисел")
print("Перші 20 чисел:", even_numbers[:20])
print("Останні 20 чисел:", even_numbers[-20:])