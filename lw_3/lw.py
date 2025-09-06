import random

# Функція для генерації матриці розміром m * n з випадковими числами від 0 до 100
def generate_matrix(m, n):
    matrix = []

    for _ in range(m):
        row = []
        for _ in range(n):
            row.append(random.randint(1, 100))
        matrix.append(row)

    return matrix

# Функція для запису матриці у файл
def write_matrix_to_file(matrix, file_name):
    try:
        f = open(file_name, 'w')

        # Запис рядків матриці у файл
        for row in matrix:
            # Запис стовпців матриці у файл
            for col in row:
                f.write(str(col) + "\t")
            f.write("\n")
    except Exception as e:
        print("Помилка при записі у файл", file_name, e)

# Функція для зчитування матриці з файлу
def read_matrix_from_file(file_name):
    try:
        matrix = []
        f = open(file_name, 'r')

        for line in f:
            row = []
            for rowCollStr in line.strip().split():
                row.append(int(rowCollStr))
            matrix.append(row)
        return matrix
    except Exception as e:
        print("Помилка при читанні з файлу", file_name, e)
        return []

# Функція для транспонування матриці (заміна рядків на стовпці)
def transpose_matrix(matrix):
    transposed = []
    rows = len(matrix)
    cols = len(matrix[0])
    
    for col in range(cols):
        new_row = []
        for row in range(rows):
            new_row.append(matrix[row][col])
        transposed.append(new_row)
    
    return transposed

# Основна частина програми
try:
    # Вказуємо розміри матриці ( 5 рядків, 4 стовпці )
    m = 5
    n = 4

    # Генерація матриці
    matrix = generate_matrix(m, n)
    print("\nЗгенерована матриця:")
    for row in matrix:
        print(row)

    # Запис згенерованої матриці у файл
    original_file = 'matrix.txt'
    write_matrix_to_file(matrix, original_file)

    # Зчитування матриці з файлу
    matrix_from_file = read_matrix_from_file(original_file)
    print("\nМатриця з файлу:")
    for row in matrix_from_file:
        print(row)

    # Транспонування матриці
    transposed_matrix = transpose_matrix(matrix_from_file)
    print("\nТранспонована матриця:")
    for row in transposed_matrix:
        print(row)

    # Запис транспонованої матриці в інший файл
    transposed_file = 'transposed_matrix.txt'
    write_matrix_to_file(transposed_matrix, transposed_file)

except Exception as e:
    print(f"Сталася помилка: {e}")