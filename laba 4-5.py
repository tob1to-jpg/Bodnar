import math

def task_1():
    print("\n--- Завдання 1: Сума (Гіпербола) ---")
    print("Примітка: Оскільки задана формула є рівнянням, а не рядом,")
    print("програма обчислить суму значень 'y' для N послідовних кроків 'x'.")
    try:
        a = float(input("Введіть параметр a: "))
        b = float(input("Введіть параметр b: "))
        n = int(input("Введіть кількість членів N: "))
        
        if a == 0 or b == 0:
            print("Параметри 'a' та 'b' не можуть дорівнювати нулю.")
            return

        total_sum = 0
        x = a  # Починаємо з x = a, щоб під коренем не було від'ємного числа
        
        for i in range(n):
            # Виражаємо y з формули гіперболи: y = b * sqrt((x^2 / a^2) - 1)
            y = b * math.sqrt((x**2 / a**2) - 1)
            total_sum += y
            print(f"Крок {i+1}: x = {x}, y = {y:.4f}")
            x += 1  # Збільшуємо x для наступного кроку
            
        print(f"\nЗагальна сума перших {n} значень y: {total_sum:.4f}")
    except ValueError:
        print("Будь ласка, вводьте числа коректно.")

def task_2():
    print("\n--- Завдання 2: Матриця ---")
    try:
        n = int(input("Введіть ціле число N (2 <= N < 99): "))
        if 2 <= n < 99:
            for i in range(1, n + 1):
                row = []
                for j in range(1, n + 1):
                    # Логіка заповнення таблиці
                    if i % 2 != 0:  # Непарний рядок (1, 3, 5...)
                        row.append(str(i) if j % 2 != 0 else "0")
                    else:           # Парний рядок (2, 4, 6...)
                        row.append("0" if j % 2 != 0 else str(i))
                print(" ".join(row))
        else:
            print("Помилка: Число N повинно бути в межах від 2 до 98.")
    except ValueError:
        print("Будь ласка, введіть ціле число.")

def task_3():
    print("\n--- Завдання 3: Обчислення з точністю ---")
    try:
        a = float(input("Введіть a: "))
        b = float(input("Введіть b: "))
        epsilon = float(input("Введіть точність epsilon (наприклад, 0.001): "))
        
        S = a**2 + b**2
        if S == 0:
            print("Результат z: 0.0")
            return
            
        # Ітераційне обчислення квадратного кореня (Метод Герона)
        x_curr = S  # Початкове наближення
        step = 1
        
        while True:
            x_next = 0.5 * (x_curr + S / x_curr)
            diff = abs(x_next - x_curr)  # Модуль "наступного доданку" (різниці)
            print(f"Ітерація {step}: поточне z = {x_next:.6f}, різниця = {diff:.6f}")
            
            if diff < epsilon:
                print(f"\nТочність досягнута! Фінальний результат z: {x_next:.6f}")
                # Для перевірки виводимо точний корінь:
                print(f"(Точне значення через math.sqrt: {math.sqrt(S):.6f})")
                break
                
            x_curr = x_next
            step += 1
    except ValueError:
        print("Будь ласка, вводьте числа коректно.")

def task_4():
    print("\n--- Завдання 4: Табулювання об'єму кулі ---")
    try:
        a = float(input("Введіть початок відрізка a: "))
        b = float(input("Введіть кінець відрізка b: "))
        h = float(input("Введіть крок h: "))
        z_limit = float(input("Введіть граничне значення z: "))
        
        if h <= 0:
            print("Крок h має бути більшим за нуль.")
            return

        r = a
        exceed_count = 0  # Лічильник значень, що перевищили z
        
        print("\n|    r    |    S(r)   |")
        print("-" * 23)
        
        while r <= b + 1e-9:  # +1e-9 щоб уникнути похибки чисел з рухомою комою
            # Формула S = (4/3) * pi * r^3
            S = (4 / 3) * math.pi * (r**3)
            print(f"| {r:7.2f} | {S:9.2f} |")
            
            if S > z_limit:
                exceed_count += 1
                if exceed_count >= 2:
                    print(f"\n[!] ТАБУЛЮВАННЯ ПРИПИНЕНО: два значення перевищили ліміт {z_limit}.")
                    break
            
            r += h
    except ValueError:
        print("Помилка введення. Використовуйте числа.")

# Головне меню програми
while True:
    print("\n" + "="*35)
    print("МЕНЮ ВАРІАНТА 2")
    print("1. Завдання 1 (Сума за гіперболою)")
    print("2. Завдання 2 (Матриця N x N)")
    print("3. Завдання 3 (Обчислення з точністю ε)")
    print("4. Завдання 4 (Табулювання S = 4/3*pi*r^3)")
    print("0. Вийти з програми")
    print("="*35)
    
    choice = input("Оберіть номер завдання (0-4): ")
    
    if choice == '1': task_1()
    elif choice == '2': task_2()
    elif choice == '3': task_3()
    elif choice == '4': task_4()
    elif choice == '0':
        print("Вихід з програми. Щасти з лабою!")
        break
    else:
        print("Неправильний вибір. Будь ласка, введіть число від 0 до 4.")