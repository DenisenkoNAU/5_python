import mysql.connector
from mysql.connector import Error
from mock_data import generate_employee

# Підключення до бази даних
def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='pythondb',
            user='root',
            password='Password123!'
        )
        if connection.is_connected():
            print("З'єднання з базою даних успішне")
            print("")
        return connection
    except Error as e:
        print(f"Помилка з'єднання: {e}")
        return None
    
# Відображення таблиці
def display_table(connection):
    try:
        cursor = connection.cursor()
        
        # Вибірка всіх даних з таблиці
        cursor.execute("SELECT * FROM it_corporation")
        rows = cursor.fetchall()

        # Виведення даних на консоль
        for row in rows:
            print(row)

        print("")
    except Error as e:
        print(f"Помилка при вибірці даних: {e}")
    finally:
        cursor.close()
    
# Створення таблиці
def create_table(connection):
    try:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS it_corporation (
                id INT AUTO_INCREMENT PRIMARY KEY,
                last_name VARCHAR(128),
                first_name VARCHAR(128),
                birthdate VARCHAR(32),
                phone VARCHAR(32),
                educ VARCHAR(32),
                position VARCHAR(64),
                department VARCHAR(128),
                skils VARCHAR(256),
                rate INT
            ) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
        """)
        print("Таблиця it_corporation створена")
        print("")
    except Error as e:
        print(f"Помилка при створенні таблиці: {e}")
    finally:
        cursor.close()

def insert_items(connection):
    try:
        cursor = connection.cursor()

        # Вставка даних в таблицю
        insert_query = """
            INSERT INTO it_corporation (last_name, first_name, birthdate, phone, educ, position, department, skils, rate)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        # Генерація даних
        data = []
        for _ in range(5):
            data.append(generate_employee())

        # Вставка даних у таблицю
        cursor.executemany(insert_query, data)
        connection.commit()

        print(f"Додано {cursor.rowcount} рядків до таблиці it_corporation")
        display_table(connection)
    except Error as e:
        print(f"Помилка при додаванні працівників: {e}")
    finally:
        cursor.close()

# Додавання нового працівника з id=11
def insert_item(connection):
    try:
        cursor = connection.cursor()
        insert_query = """
            INSERT INTO it_corporation (last_name, first_name, birthdate, phone, educ, position, department, skils, rate)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        data = generate_employee()
        cursor.execute(insert_query, data)
        connection.commit()
        print("Додано працівника")
        display_table(connection)
    except Error as e:
        print(f"Помилка при додаванні працівника: {e}")
    finally:
        cursor.close()

# Вибір працівників, телефон яких починається на "+3805" і вони не "адміністратори БД"
def select_items(connection):
    try:
        cursor = connection.cursor()
        query = """
            SELECT * FROM it_corporation
            WHERE position != 'адміністратор БД' AND phone LIKE '+3805%'
        """
        cursor.execute(query)
        result = cursor.fetchall()
        print("Обрані працівники: телефон яких починається на \"+3805\" і вони не \"адміністратори БД\"")
        for row in result:
            print(row)
        print("")
    except Error as e:
        print(f"Помилка при виборі даних: {e}")
    finally:
        cursor.close()

connection = create_connection()
if connection:
    create_table(connection)
    insert_items(connection)
    insert_item(connection)
    select_items(connection)
    connection.close()


# Docker
# docker exec -it nau_mysql_server mysql -u root -p
# SHOW DATABASES;
# SHOW TABLES;
# use pythondb;
# DELETE FROM it_corporation;
# drop table it_corporation;
# exit;