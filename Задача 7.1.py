n = int(input("Введіть число для таблиці множення: "))

if n <= 0:
    print("Помилка: число має бути додатним")
else:
    print(f"Таблиця множення на {n}:")
    product = 0
    for i in range(1, 11):
        product += n
        print(f"{n:>3} x {i:>2} = {product:>4}")
    print(f"Інваріант: після 10 кроків добуток = {n} * 10 = {product}")