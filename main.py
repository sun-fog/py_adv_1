import application.salary
from application.db.people import get_employees as empl
from datetime import date

if __name__ == '__main__':
    # Бухгалтерия
    today = date.today()
    print(f"Сегодня: {today}")
    application.salary.calculate_salary()
    empl()