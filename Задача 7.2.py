n = int(input("Введіть номер числа Фібоначчі (n >= 0): "))

if n < 0:
    print("Помилка: n не може бути від'ємним")
else:
    previous = 0
    current = 1
    step = 0
    while step < n:
        previous, current = current, previous + current
        step += 1
    print(f"F({n}) = {previous}")