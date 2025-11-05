def get_salary(employee_name=None):
    salary = {
        "Иван Иванов": 50000,
        "Петр Петров": 75000,
        "Мария Сидорова": 60000,
        "Анна Козлова": 55000,
        "Сергей Смирнов": 80000
    }
    if(employee_name is None):
        return salary
    elif(employee_name in salary):
        return salary[employee_name]
    else:
        return (f"Сотрудник '{employee_name}' не найден в базе данных")