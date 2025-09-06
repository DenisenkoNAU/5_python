print("Написати програму, яка в циклі обчислює суму ряду 3^n * n! / n^n із виведенням результату суми (не n-го члена) для кожної ітерації. \
      \nДля виходу натиснути 'q'\n")

while True:
    # Зчитування з клавіатури
    user_input = input("Введіть кількість членів ряду: ")
    if user_input.lower() == "q":
        break

    try:
        # Валидация
        count = int(user_input)
        if count <= 0:
            raise ValueError("Число має бути більше нуля")

        # Обчислення результату
        result = 0

        n = 1
        while n <= count:

            # факториал
            factorial_result = n
            factorial_n = n - 1
            while factorial_n > 0:
                factorial_result = factorial_result * factorial_n
                factorial_n -= 1

            # додаємо поточний член ряду до загальної суми
            result += ((3 ** n) * factorial_result) / (n ** n)
            print("Після додавання", n, ":", "сума =", result)
            n += 1
        
        print("")
        # break
    except:
        print("Введіть натуральне число (або 'q' для виходу)\n")
