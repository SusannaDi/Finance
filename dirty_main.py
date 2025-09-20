from application.bd.people import *
from application.salary import *
from datetime import date

if __name__ == '__main__':
    print('Текущая дата: ', date.today())
    get_employees()
    calculate_salary()