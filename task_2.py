def filter_values_outside_range(values_list, min_value, max_value):
    for value in values_list:
        if value < min_value or value > max_value:
            yield value


numbers = [1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
print(f"Початковий список: {numbers}")

min_val = int(input("Введіть мінімальне значення діапазону: "))
max_val = int(input("Введіть максимальне значення діапазону: "))

filtered_numbers = list(filter_values_outside_range(numbers, min_val, max_val))
print(f"Значення поза діапазоном [{min_val}, {max_val}]: {filtered_numbers}")