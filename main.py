from application.salary import get_salary
from application.bd.people import get_peple
import datetime
from colorama import init, Fore, Back, Style


if __name__ == '__main__':
    print(datetime.date.today())
    print(get_peple())
    salary = get_salary("Иван Иванов")
    print(Fore.GREEN + f"Зарплата Ивана Иванова: {salary} руб.")

