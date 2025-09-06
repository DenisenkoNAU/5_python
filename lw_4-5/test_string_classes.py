import unittest
from string_classes import StringManipulation, UppercaseString, LowercaseString

# Тести для суперкласу StringManipulation
class TestStringManipulation(unittest.TestCase):

    # Створюємо об'єкт суперкласу для тестування
    def setUp(self):
        self.string_obj = StringManipulation("HelloWorld")

    # Перевірка отримання рядка
    def test_get_string(self):
        self.assertEqual(self.string_obj.get_string(), "HelloWorld")

    # Перевірка довжини рядка
    def test_length(self):
        self.assertEqual(self.string_obj.length, 10)

    # Тест вставки символу на правильну позицію
    def test_insert_symbol(self):
        self.string_obj.insert_symbol(5, "*")
        self.assertEqual(self.string_obj.get_string(), "Hello*World")

    # Тест вставки числа
    def test_insert_int_symbol(self):
         with self.assertRaises(TypeError):
            self.string_obj.insert_symbol(5, 5)

    # Тест на неправильний індекс для вставки
    def test_insert_symbol_out_of_bounds(self):
        with self.assertRaises(ValueError):
            self.string_obj.insert_symbol(50, "*")
    
    # Тест на неправильний індекс для вставки
    def test_insert_symbol_out_of_bounds(self):
        with self.assertRaises(ValueError):
            self.string_obj.insert_symbol(-1, "*")

    # Тест на неправильний індекс для вставки
    def test_insert_symbol_out_of_bounds(self):
        with self.assertRaises(ValueError):
            self.string_obj.insert_symbol(1.1, "*")

    # Тест на неправильний індекс для вставки
    def test_insert_symbol_out_of_bounds(self):
        with self.assertRaises(TypeError):
            self.string_obj.insert_symbol("test", "*")

    # Тест для перевірки некоректного типу даних
    def test_invalid_string(self):
        with self.assertRaises(TypeError):
            StringManipulation(12345)

# Тести для похідного класу UppercaseString
class TestUppercaseString(unittest.TestCase):

    # Створюємо об'єкт для тестування
    def setUp(self):
        self.uppercase_string = UppercaseString("hello")

    # Тест перевіряє, чи рядок перетворено на великі літери
    def test_uppercase_conversion(self):
        self.assertEqual(self.uppercase_string.get_string(), "HELLO")

    # Перевірка вставки через '/'
    def test_insert_symbol(self):
        self.uppercase_string.insert_symbol(3, "z")
        self.assertEqual(self.uppercase_string.get_string(), "HEL/ZLO")

    # Тест вставки числа
    def test_insert_int_symbol(self):
        with self.assertRaises(TypeError):
            self.uppercase_string.insert_symbol(5, 5)

    # Тест для перевірки некоректного типу даних
    def test_invalid_string(self):
        with self.assertRaises(TypeError):
            TestUppercaseString(12345)

# Тести для похідного класу LowercaseString
class TestLowercaseString(unittest.TestCase):

    # Створюємо об'єкт для тестування
    def setUp(self):
        self.lowercase_string = LowercaseString("HELLO")

    # Тест перевіряє, чи рядок перетворено на малі літери
    def test_lowercase_conversion(self):
        self.assertEqual(self.lowercase_string.get_string(), "hello")

    # Перевірка вставки через '\\'
    def test_insert_symbol(self):
        self.lowercase_string.insert_symbol(3, "Z")
        self.assertEqual(self.lowercase_string.get_string(), "hel\\zlo")

    # Тест вставки числа
    def test_insert_int_symbol(self):
        with self.assertRaises(TypeError):
            self.lowercase_string.insert_symbol(5, 5)

    # Тест для перевірки некоректного типу даних
    def test_invalid_string(self):
        with self.assertRaises(TypeError):
            TestLowercaseString(12345)

# Запуск тесту python -m unittest -v test_string_classes.py
# if __name__ == "main":
#     unittest.main()
    
unittest.main()