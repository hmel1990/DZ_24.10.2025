
"""
1. Создайте приложение, которое позволяет вести учет расходов. Данное приложение должно реализовывать паттерн MVC. 
Функционал:
- Возможность добавить новый расход
- Удаление существующего расхода по id
- Запрос списка расходов
- Вывод общей суммы расходов
"""

from datetime import datetime


def get_current_timestamp():
    return int(datetime.timestamp(datetime.now()))

def get_date_now():
    return str(datetime.now())

# ======= MODEL =======

class Expense:
    __id: int
    category: str
    amount: float
    date: str
    description: str

    def __init__(self, _category, _amount, _description):
        self.__id = get_current_timestamp()
        self.category = _category
        self.amount = float(_amount)
        self.description = _description
        self.date = get_date_now()

    @property
    def id(self):
        return self.__id

    def __str__(self):
        return (f"Expense ID: {self.id}\n"
                f"Category: {self.category}\n"
                f"Amount: {self.amount:.2f}\n"
                f"Description: {self.description}\n"
                f"Date: {self.date}")

class Model:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense: Expense):
        self.expenses.append(expense)

    def get_expense(self, id) -> Expense:
        for e in self.expenses:
            if e.id == id:
                return e
        return None

    def delete_expense(self, id):
        expense = self.get_expense(id)
        if not expense:
            return False
        self.expenses.remove(expense)
        return True

    def get_expenses(self):
        return self.expenses

    def get_total_sum(self):
        return sum(e.amount for e in self.expenses)


# ======= VIEW =======

class View:
    def show_menu(self):
        print("\n==== Подсчет расходов ====")
        print("1. ПОказать все расходы")
        print("2. добавить новый расход")
        print("3. Удаление существующего расхода по id")
        print("4. Вывод общей суммы расходов")
        print("5. Выход")
        return int(input("Выберите пункт меню (1-5): "))

    def show_message(self, message: str):
        print(message)

    def create_expense(self):
        category = input("Введите категорию: ")
        amount = input("Введите сумму: ")
        description = input("Введите описание: ")
        return Expense(category, amount, description)

    def delete_expense(self, expenses):
        self.show_expenses(expenses)
        return int(input("Введите ID расхода для удаления: "))

    def show_expenses(self, expenses):
        if not expenses:
            print("Расходы не найдены.")
            return
        for exp in expenses:
            print("-" * 30)
            print(exp)
            print("-" * 30, "\n")


# ======= CONTROLLER =======

class Controller:
    def __init__(self, model: Model, view: View):
        self.model = model
        self.view = view

    def action_add_expense(self):
        expense = self.view.create_expense()
        self.model.add_expense(expense)
        self.view.show_message("Расход добавлен успешно!")

    def action_delete_expense(self):
        if not self.model.get_expenses():
            self.view.show_message("Расходы для удалениея не найден.")
            return
        delete_id = self.view.delete_expense(self.model.get_expenses())
        if self.model.delete_expense(delete_id):
            self.view.show_message("Расход удален успешно!")
        else:
            self.view.show_message("Расход не найден!")

    def action_show_expenses(self):
        self.view.show_expenses(self.model.get_expenses())

    def action_show_total(self):
        total = self.model.get_total_sum()
        self.view.show_message(f"Total expenses: {total:.2f}")


# ======= MAIN APP =======

app = Controller(Model(), View())

while True:
    result = app.view.show_menu()
    match result:
        case 1:
            app.action_show_expenses()
        case 2:
            app.action_add_expense()
        case 3:
            app.action_delete_expense()
        case 4:
            app.action_show_total()
        case 5:
            print("Exit!")
            break
        case _:
            print("Invalid menu item!")
