from decimal import Decimal 
def get_group_balances(group):
    balances={}
    for member in group.membership_set.all():
        balances[member]=Decimal('0')     
    for expense in group.expense_set.all():
        balances[expense.paid_by] += expense.amount
        for split in expense.split_set.all():
            balances[split.member] -= split.share
        
        
    return balances
        