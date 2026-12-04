class Expense:
    def __init__(self, category, amount, date):
        self.category = category
        self.amount = amount
        self.date = date

    def __str__(self):
        return f"[{self.date}] {self.category}: {self.amount} грн"


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def show_expenses(self):
        if not self.expenses:
            print("Немає зареєстрованих витрат.")
        else:
            for exp in self.expenses:
                print(exp)

    def total_expenses(self):
        return sum(exp.amount for exp in self.expenses)

    def delete_by_date(self, date):
        initial_count = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.date != date]
        return initial_count - len(self.expenses)

    def delete_by_category(self, category):
        initial_count = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.category.strip().lower() != category.strip().lower()]
        return initial_count - len(self.expenses)



tracker = ExpenseTracker()


while True:
    print("\n--- КАЛЬКУЛЯТОР ВИТРАТ ---")
    print("1. Додати витрату")
    print("2. Переглянути всі витрати")
    print("3. Показати загальну суму витрат")
    print("4. Видалити витрати")
    print("5. Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        category = input("Введіть категорію: ")
        amount = float(input("Введіть суму (грн): "))
        date = input("Введіть дату (дд.мм.рррр): ")
        tracker.add_expense(Expense(category, amount, date))
        print("Витрату додано!")

    elif choice == "2":
        print("\n--- Усі витрати ---")
        tracker.show_expenses()

    elif choice == "3":
        print(f"\nЗагальна сума витрат: {tracker.total_expenses()} грн")

    elif choice == "4":
        if not tracker.expenses:
            print("Немає зареєстрованих витрат для видалення.")
            continue

        print("\nВиберіть варіант видалення:")
        print("1. За датою")
        print("2. За категорією")
        del_choice = input("Ваш вибір: ")

        if del_choice == "1":
            date_to_del = input("Введіть дату для видалення (дд.мм.рррр): ")
            deleted = tracker.delete_by_date(date_to_del)
            print(f"Видалено витрат: {deleted}")

        elif del_choice == "2":
            cat_to_del = input("Введіть категорію для видалення: ")
            deleted = tracker.delete_by_category(cat_to_del)
            print(f"Видалено витрат: {deleted}")
        else:
            print("Невірний вибір варіанту видалення.")

    elif choice == "5":
        print("До побачення!")
        break
    else:
        print("Невірний вибір. Спробуйте ще раз.")