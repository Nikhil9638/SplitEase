from decimal import Decimal


def total_expenses(expenses):
    total = 0
    for name, item in expenses.items():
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


def get_balance(expenses):
    balance = {}
    for name, item in expenses.items():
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

