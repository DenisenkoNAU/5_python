print("Задані два цілі числа A та В (Введення і виведення даних здійснювати через консоль).\
      \nВиведіть всі числа від A до B включно, у порядку зростання, якщо A < B, або у порядку спадання у протилежному випадку \
      \nДля виходу натиснути 'q'\n")

# Функція для введення цілого числа
def inp_value(name):
    try:
        user_input = input(name)

        # Перевірка для виходу із програми
        if user_input.lower() == "q":
            return "q"

        return int(user_input)
    except ValueError:
        raise ValueError("Введіть ціле число (або 'q' для виходу)")

# Функція для збереження ряду у список
def collect_numbers(a, b):
    numbers = []
    if a < b:
        for num in range(a, b + 1, 1):
            numbers.append(num)
    else:
        for num in range(a, b - 1, -1):
            numbers.append(num)
    return numbers

# Основна частина програми
while True:
    try:
        # Введення значень A та B
        A = inp_value("Введіть число A: ")
        if A == 'q':
            break

        B = inp_value("Введіть число B: ")
        if B == 'q':
            break

        # Отримання зібраних чисел
        numbers = collect_numbers(A, B)

        # Виведення списку чисел
        print("Значення числа А", A)
        print("Значення числа B", B)
        print("Зібрані числа", numbers)
        print("")
    except ValueError as e:
        print(e)
        print("")
