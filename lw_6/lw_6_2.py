import numpy as np
import matplotlib.pyplot as plt

# Функція 1 Y(x)=5*sin(1/x)*cos(x^2)^3, x=[-4...4]
def function1(x):
    return 5 * np.sin(1/x) * np.cos(x**2)**3

# Функція 2 Y(x)=sin(x)*(1/x)*cos(x^2+1/x), x=[-2...2]
def function2(x):
    return np.sin(x) * (1/x) * np.cos(x**2 + 1/x)

# Створюємо масив значень x1 від -4 до 4, кількість точок 200
x1 = np.linspace(-4, 4, 200)
y1 = function1(x1)

# Створюємо масив значень x2 від -2 до 2, кількість точок 100
x2 = np.linspace(-2, 2, 100)
y2 = function2(x2)

# Заголовки графіків
label_1 = "Y(x)=5*sin(1/x)*cos(x^2)^3, x=[-4...4]"
label_2 = "Y(x)=sin(x)*(1/x)*cos(x^2+1/x), x=[-2...2]"
xlabel = "Значення X"
ylabel = "Значення Y(x)"

# а) на одному полі
def graphics_one_plot():
    # Встановлюємо розмір графіка (ширина, висота) в дюймах
    plt.figure(figsize=(10, 5))

    # Будуємо графіки функцій
    plt.plot(x1, y1, label=label_1, color="blue")
    plt.plot(x2, y2, label=label_2, color="orange")

    # Встановлюємо заголовок графіка
    plt.title("Графіки функцій на одному полі")

    # Встановлюємо мітки для осі X та Y
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)

    # Додаємо легенду та сітку
    plt.legend()
    plt.grid()

# б) на різних полях однієї фігури.
def graphics_two_plot():
    # Встановлюємо розмір графіка (ширина, висота) в дюймах
    plt.figure(figsize=(10, 8))

    # Будуємо графіки функцій
    plt.subplot(2, 1, 1)
    plt.plot(x1, y1, label=label_1, color="blue")
    plt.title(f"Графіки функції {label_1}")
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.legend()
    plt.grid()

    # Будуємо графіки функцій
    plt.subplot(2, 1, 2)
    plt.plot(x2, y2, label=label_2, color="orange")
    plt.title(f"Графіки функції {label_2}")
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.legend()
    plt.grid()

    # Регулює параметри підграфіків у фігурі
    plt.tight_layout()

graphics_one_plot()
graphics_two_plot()

# Показ графіків
plt.show()
