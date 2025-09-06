print("Написати програму, яка виконує цілочисельне ділення натуральних чисел через операцію віднімання, не використовуючи операцію ділення. \
      \nДля виходу натиснути 'q'\n")

while True: 
    try:
        # Зчитування чисел з клавіатури
        user_input_1 = input("Введіть ділене число: ")
        if user_input_1.lower() == 'q':
            break
        num1 = int(user_input_1)
        if num1 <= 0:
            raise ValueError("Число має бути більше нуля")

        user_input_2 = input("Введіть дільник: ")
        if user_input_2.lower() == 'q':
            break
        num2 = int(user_input_2)
        if num2 <= 0:
            raise ValueError("Число має бути більше нуля")

        # Обчислення результату
        n = 0
        result = num1

        # Ділення через операцію віднімання
        while result >= num2:
            result -= num2
            n += 1

        print("Результат ділення:", n)
        print("")
        # break
    except ValueError:
        print("Введіть коректні натуральні числа (або 'q' для виходу)\n")
