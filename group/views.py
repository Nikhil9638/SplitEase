from django.shortcuts import render,get_object_or_404
# Create your views here.
from logic import settle_up
from .services import get_group_balances
from django.http import HttpResponse,Http404
from .models import Group,Membership,Expense
def group_list(request):
    groups = Group.objects.all()
    return render(request , "group/group_list.html",{"groups":groups})


def group_detail(request,group_id):
    group= get_object_or_404(Group,pk=group_id)
    expenses = group.expense_set.all()
    balance = get_group_balances(group)
    payments=[]
    split_ok = sum(balance.values())==0
    if balance and split_ok:
        payments = settle_up(balance)
    return render(request,"group/group_detail.html",{
        "group":group,
        "expenses":expenses,
        "balance":balance,
        "payments":payments,
        "split_ok":split_ok
    })

    


