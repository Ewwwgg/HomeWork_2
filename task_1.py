def get_odd_numbers(start, end):
    for number in range(start, end + 1):
        if number % 2 != 0:
            yield number


start_range = int(input("Введіть початок діапазону: "))
end_range = int(input("Введіть кінець діапазону: "))

print(f"Непарні числа від {start_range} до {end_range}:")
for odd_num in get_odd_numbers(start_range, end_range):
    print(odd_num, end=" ")
print()