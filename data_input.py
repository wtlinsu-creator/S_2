def input_coll():
    colleagues = {}
    while True:
        name = input("Введіть ім'я співробітника або 'stop' щоб закінчити: ")
        if name.lower() == 'stop':
            break
        wage = float(input("Введіть заробітну плату колеги: "))
        w_days = int(input("Введіть кількість відпрацьованих днів: "))
        colleagues[name] = {'Зарплата': wage, 'Дні': w_days}
    return colleagues
colleagues = input_coll()