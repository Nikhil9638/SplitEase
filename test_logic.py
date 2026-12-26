from decimal import Decimal
from logic import Group, get_balance, split_expense ,settle_up

def test_split_100_by_3_loses_no_money():
    result = split_expense(Decimal("100"), ["Nikhil","Darshil", "Deeti"])
    assert sum(result.values()) == Decimal("100")
    
    
def test_split_50_by_3():
    result= split_expense(Decimal("600"),["asha","fix"])
    assert result == {"asha":Decimal("300"),"fix":Decimal("300")}
    
def test_trip_balances():
    expenses = {
        "Nikhil": [{"Amount": Decimal("3000"), "Expense": "Hotel", "split_to": ["Nikhil", "Darshil", "Deeti"]}],
        "Darshil": [{"Amount": Decimal("900"), "Expense": "Food", "split_to": ["Nikhil", "Darshil", "Deeti"]}],
        "Deeti": [{"Amount": Decimal("600"), "Expense": "taxi", "split_to": ["Darshil", "Deeti"]}]
    }
    result = get_balance(expenses)
    assert result == {"Nikhil": Decimal("1700"),"Darshil":Decimal("-700"),"Deeti":Decimal("-1000")}   # add Darshil and Deeti
    
def test_balance_add_up_to_zero():
    expenses = {
        "Nikhil" : [{"Amount":Decimal("100"),"Expense":"Tea","split_to":["Nikhil","Darshil","Deeti"]}],   
    }
    result = get_balance(expenses)
    assert sum(result.values()) == 0
    
def test_settle_up_trip():
    result = settle_up({"Nikhil":Decimal("1700"),"Darshil":Decimal("-700"),"Deeti":Decimal("-1000")})
    assert result == [("Deeti","Nikhil",Decimal("1000")),("Darshil","Nikhil",Decimal("700"))]
    

def test_settle_up_2():
    result = settle_up({"Deeti": Decimal("-300"), "Darshil": Decimal("300")})
    assert result == [("Deeti", "Darshil", Decimal("300"))]
def test_groups_keep_separate_expenses():
    goa = Group("Goa Trip")
    manali = Group("Manali Trip")
    goa.add_expense("Nikhil", Decimal("300"), "Tea", ["Nikhil", "Deeti"])
    assert manali.expenses == {}