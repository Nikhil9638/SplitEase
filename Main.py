from decimal import Decimal, InvalidOperation

Expenses = {}


def ask_amount():
    while True:
        try:
            amount = Decimal(input("Enter a Amount:"))
            if amount > 0 and amount == round(amount, 2):
                return amount
        except InvalidOperation:
            pass
        print("Enter an amount above 0, like 500 or 99.50")


def ask_count():
    while True:
        try:
            count = int(input("How many members to divide:"))
            if count > 0:
                return count
        except ValueError:
            pass
        print("Enter a whole number, 1 or more")


def ask_members():
    count = ask_count()
    names = []
    while len(names) < count:
        user_name = input("Enter name:- ").strip().title()
        if user_name == "":
            print("Name cannot be empty")
        elif user_name in names:
            print(f"{user_name} is already added")
        else:
            names.append(user_name)
    return names


def add_expense():
    name = input("Enter a Paid by:").strip().title()
    while name == "":
        print("Name cannot be empty")
        name = input("Enter a Paid by:").strip().title()
    amount = ask_amount()
    expense = input("Enter a Expense:")
    group_member_name = ask_members()
    if name not in Expenses:
        Expenses[name] = []
    Expenses[name].append({
        "Amount": amount,
        "Expense": expense,
        "split_to": group_member_name,
    })


def total_expenses():
    total = 0
    for name, item in Expenses.items():
        for entry in item:
            total += entry['Amount']
    return total


def split_expense(amount, names):
    paise = int(amount * 100)
    share = paise // len(names)
    leftover = paise % len(names)
    result = {}
    for name in names:
        if leftover > 0:
            result[name] = Decimal(share + 1) / 100
            leftover = leftover - 1
        else:
            result[name] = Decimal(share) / 100
    return result


def get_balance():
    balance = {}
    for name, item in Expenses.items():
        for entry in item:
            amount = entry['Amount']
            balance[name] = balance.get(name, Decimal('0')) + amount
            split = split_expense(amount, entry['split_to'])
            for person, share in split.items():
                balance[person] = balance.get(person, Decimal('0')) - share
    return balance


def settle_up(balance):
    balance = balance.copy()
    payments = []
    while True:
        giver = min(balance, key=balance.get)
        taker = max(balance, key=balance.get)
        if balance[taker] == 0:
            break
        amount = min(-balance[giver], balance[taker])
        payments.append((giver, taker, amount))
        balance[giver] += amount
        balance[taker] -= amount
    return payments


while True:
    print("Menu\n1.Add Expense\n2.Show Expense\n3.Exit\n4.Settlement")
    choice = input("Enter a choice:").strip()
    match choice:
        case "1":
            add_expense()
        case "2":
            for name, item in Expenses.items():
                for entry in item:
                    split = split_expense(entry['Amount'], entry['split_to'])
                    print(f"{entry['Expense']} :{entry['Amount']} Paid by {name}")
                    for person, share in split.items():
                        print(f"{person} : {share}")
            total = total_expenses()
            print(f"Your total Expense is:{total}")
        case "3":
            break
        case "4":
            if not Expenses:
                print("Add an expense first")
            else:
                payments = settle_up(get_balance())
                if not payments:
                    print("Everyone is settled")
                for giver, taker, amount in payments:
                    print(f"{giver} pays {taker} {amount}")
        case _:
            print("Choose 1, 2, 3 or 4")
