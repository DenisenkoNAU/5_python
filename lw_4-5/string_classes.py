# Суперклас "Рядки"
class StringManipulation:
    # Конструктор класу
    def __init__(self, string):
        self._validate_string(string)
        # Приватна змінна для рядка
        self.__string = string

    # Метод для проверки, что значение является строкой
    @staticmethod
    def _validate_string(value):
        if not isinstance(value, str):
            raise TypeError("Значення має бути рядком")
        
    # Метод для проверки, что значение является строкой
    @staticmethod
    def _validate_int(value):
        if not isinstance(value, int):
            raise TypeError("Значення \"index\" має бути числом")

    # Отримання значення приватної змінної довжини рядка
    @property
    def length(self):
        return len(self.__string)

    # Метод для вставки символу в рядок на певну позицію
    def insert_symbol(self, index, symbol):
        self._validate_int(index)
        self._validate_string(symbol)
        
        if index < 0 or index > len(self.__string):
            raise ValueError("Неправильний індекс")

        # вставки символу
        self.__string = self.__string[:index] + symbol + self.__string[index:]

    # Метод для отримання значення рядка.
    def get_string(self):
        return self.__string

# Похідний клас "Великі букви"
class UppercaseString(StringManipulation):
    def __init__(self, string):
        super()._validate_string(string)
        # Перетворення на великі букви
        super().__init__(string.upper())

    # Перевизначений метод для вставки через символ '/'
    def insert_symbol(self, index, symbol):
        super()._validate_string(symbol)
        super().insert_symbol(index, '/' + symbol.upper())

# Похідний клас "Малі букви"
class LowercaseString(StringManipulation):
    def __init__(self, string):
        super()._validate_string(string)
        # Перетворення на малі букви
        super().__init__(string.lower())

    # Перевизначений метод для вставки через символ '\\'
    def insert_symbol(self, index, symbol):
        super()._validate_string(symbol)
        super().insert_symbol(index, '\\' + symbol.lower())
