from application.bd.people import get_employees
from application.salary import calculate_salary
from datetime import date

if __name__ == '__main__':
    print('Текущая дата: ', date.today())
    get_employees()
    calculate_salary()