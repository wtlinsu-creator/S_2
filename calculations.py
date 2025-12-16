from data_input import input_coll, colleagues


def calculate_wage(coll_info):
    for colleague, details in coll_info.items():
        monthly_wage = (details['Зарплата'] / 30) * details['Дні']
        print(monthly_wage)
        print(f"Зарплата співробітника {colleague} за місяць дорівнює {monthly_wage}.")

calculate_wage(colleagues)
