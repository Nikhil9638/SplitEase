from decimal import Decimal 
from django.db import transaction
from logic import split_expense
from .models import Expense,Split,Group
def create_expense(group,paid_by,description,amount,members):
    with transaction.atomic():
        expense = Expense.objects.create(
            group = group , paid_by=paid_by,description = description ,amount =amount
        )
        share = split_expense(amount,members)
        for member ,share in share.items():
            Split.objects.create(expense=expense,member=member,share=share)
    return expense
def get_group_balances(group):
    balances={}
    for member in group.membership_set.all():
        balances[member]=Decimal('0')     
    for expense in group.expense_set.all():
        balances[expense.paid_by] += expense.amount
        for split in expense.split_set.all():
            balances[split.member] -= split.share
        
        
    return balances
def groups_for(user):
    return Group.objects.filter(membership__user=user).distinct()
        