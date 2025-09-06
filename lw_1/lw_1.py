print("Написати програму порівняння двох чисел. \
      \nДля виходу натиснути 'q'\n")

while True: 
    try:
        # Зчитування чисел з клавіатури
        user_input_1 = input("Введіть перше число: ")
        if user_input_1.lower() == 'q':
            break
        num1 = float(user_input_1)

        user_input_2 = input("Введіть друге число: ")
        if user_input_2.lower() == 'q':
            break
        num2 = float(user_input_2)

        # Порівняння чисел
        if num1 > num2:
            print(f"{num1} більше за {num2}")
        elif num1 < num2:
            print(f"{num1} менше за {num2}")
        else:
            print(f"{num1} дорівнює {num2}")

        print("")
        # break
    except ValueError:
        print("Введіть коректні числа (або 'q' для виходу)\n")

