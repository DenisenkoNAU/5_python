import random
from faker import Faker

# Створюємо об'єкт Faker для генерації випадкових даних
fake = Faker('uk_UA')

def generate_employee():
    positions = ['програміст', 'стажер', 'адміністратор БД']
    skills = ['Python', 'SQL', 'MySQL','C++', 'Java']
    educations = ['вища', 'середня']
    departments = ['Відділ проектування']

    last_name = fake.last_name()
    first_name = fake.first_name()
    birthdate = fake.date_of_birth(minimum_age=20, maximum_age=60).strftime("%Y-%m-%d")
    phone = random.choice(['+3805', '+3809']) + str(random.randint(10000000, 99999999))
    education = random.choice(educations)
    position = random.choice(positions)
    department = random.choice(departments)
    skill = random.choice(skills)
    rate = random.randint(10000, 50000)
    
    return (last_name, first_name, birthdate, phone, education, position, department, skill, rate)
