import random

def calculate_salary():
    salary = random.randint(10000, 150000)
    return salary

if __name__ == '__main__':
    print(calculate_salary())