from string_classes import UppercaseString, LowercaseString

def print_string_info(string_obj):
    print(f"Клас {string_obj.__class__.__name__} значення рядка:", string_obj.get_string())
    print(f"Клас {string_obj.__class__.__name__} довжина рядка:", string_obj.length)

# Первинне значення рядка
user_input = input("Введіть рядок: ")

# Створення об'єктів класів
uppercase_string = UppercaseString(user_input)
lowercase_string = LowercaseString(user_input)

print_string_info(uppercase_string)
print("")

print_string_info(lowercase_string)
print("")

user_insert_symbol_input = input("Введіть рядок/символ для вставки: ")
user_insert_index_input = input("Введіть індекс вставки рядоку/символу: ")
print("")

try:
    insert_index = 0
    try:
        insert_index = int(user_insert_index_input)
    except ValueError:
        raise ValueError("Індекс вставки повинен бути ціле число")

    uppercase_string.insert_symbol(insert_index, user_insert_symbol_input)
    lowercase_string.insert_symbol(insert_index, user_insert_symbol_input)

    print_string_info(uppercase_string)
    print("")

    print_string_info(lowercase_string)
    print("")
except ValueError as e:
    print("")
    print(f"Помилка: {e}")
    print("")
