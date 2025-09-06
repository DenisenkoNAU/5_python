print("Написати програму, яка виконує множення натуральних чисел через операцію додавання, не використовуючи операцію множення. \
      \nДля виходу натиснути 'q'\n")

while True: 
    try:
        # Зчитування чисел з клавіатури
        user_input_1 = input("Введіть перше число: ")
        if user_input_1.lower() == 'q':
            break
        num1 = int(user_input_1)
        if num1 <= 0:
            raise ValueError("Число має бути більше нуля")

        user_input_2 = input("Введіть друге число: ")
        if user_input_2.lower() == 'q':
            break
        num2 = int(user_input_2)
        if num2 <= 0:
            raise ValueError("Число має бути більше нуля")

        # Обчислення результату
        result = 0

        # Множення через додавання
        n = 0
        while n < num2:
            result += num1
            n += 1

        print("Результат множення:", result)
        print("")
        # break
    except ValueError:
        print("Введіть коректні натуральні числа (або 'q' для виходу)\n")
