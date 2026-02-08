import datetime
from application.salary import calculate_salary
from application.db.people import get_employees

name = input('Введите имя сотрудника: ')
print(f'Дата - {datetime.date.today()}')
print(f'У сотрудника {get_employees(name)} зарплата - {calculate_salary()}')