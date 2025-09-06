import matplotlib.pyplot as plt

# Список значень x від 0 до 20 з кроком 2
x = [i for i in range(0, 22, 2)]
    
# Значення y=x*2
y = [i*2 for i in x]

# Встановлюємо розмір графіка (ширина, висота) в дюймах
plt.figure(figsize=(10, 5))

# Будуємо графік
plt.plot(x, y, label="y=x*2", color="blue", marker="o")

# Встановлюємо заголовок графіка
plt.title("Графіки функції y=x*2")

# Встановлюємо мітки для осі X та Y
plt.xlabel("Значення X", fontsize=12)
plt.ylabel("Значення Y(x)", fontsize=12)

# Додаємо легенду та сітку
plt.grid()
plt.legend()

# Показ графіка
plt.show()
