import numpy as np
import matplotlib.pyplot as plt

# Створюємо масив значень x від -5 до 5, кількість точок 100
x = np.linspace(-5, 5, 20)

# Визначаємо функції y = |x|, y = x^3, y = (1/3)^x
y1 = np.abs(x)
y2 = x**3 
y3 = (1/3)**x

# Встановлюємо розмір графіка (ширина, висота) в дюймах
plt.figure(figsize=(10, 5))

# Будуємо графіки функцій
plt.plot(x, y1, label='y=|x|', color='blue', linestyle='-', marker='o')
plt.plot(x, y2, label='y=x^3', color='orange', linestyle='--', marker='s')
plt.plot(x, y3, label='y=(1/3)^x', color='green', linestyle=':', marker='D')

# Встановлюємо заголовок графіка
plt.title('Графіки математичних функцій', fontsize=16, color='red')

# Встановлюємо мітки для осі X та Y
plt.xlabel('Значення X', fontsize=12, color='blue')
plt.ylabel('Значення Y', fontsize=12, color='blue')

# Додаємо легенду та сітку, розміщуючи легенду в нижньому правому кутку
plt.legend(loc='lower right')
plt.grid()

# Зберігаємо зображення у файли .png та .pdf
plt.savefig('lw_6_3.png', format='png')
plt.savefig('lw_6_3.pdf', format='pdf')

# Показ графіка
plt.show()
