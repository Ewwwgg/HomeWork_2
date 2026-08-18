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
def get_even_numbers_in_range(start=0, end=100000):
    first_even = start if start % 2 == 0 else start + 1
    return list(range(first_even, end + 1, 2))


print("Тестування з різними діапазонами:")

print("\n1. Діапазон від 0 до 1000:")
result1 = get_even_numbers_in_range(0, 1000)
print(f"Знайдено {len(result1)} парних чисел")

print("\n2. Діапазон від 50 до 150:")
result2 = get_even_numbers_in_range(50, 150)
print(f"Знайдено {len(result2)} парних чисел: {result2}")

print("\n3. Великий діапазон від 0 до 500000:")
result3 = get_even_numbers_in_range(0, 500000)
print(f"Знайдено {len(result3)} парних чисел")