from django.shortcuts import render,get_object_or_404,redirect
from django.db import transaction
# Create your views here.
from logic import settle_up
from .services import get_group_balances,create_expense, groups_for
from django.http import HttpResponse,Http404
from .models import Group,Membership,Expense
from .forms import GroupForm,ExpenseForm
from django.contrib.auth.decorators import login_required

def home(request):
    if request.user.is_authenticated:
        return redirect("group_list")
    return render(request,"group/home.html")

@login_required
def  group_create(request):

    if request.method == "POST":
        form = GroupForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                group = Group.objects.create(name=form.cleaned_data["name"])
                Membership.objects.create(group=group,name=request.user.username,user=request.user)
                for name in form.cleaned_data["members"]:
                    Membership.objects.create(group=group,name=name)
            
            return redirect("group_detail",group_id=group.id)
    else:
        form=GroupForm()

    return render(request,"group/group_form.html",{"form":form})
@login_required
def new_expense(request,group_id):
    group=get_object_or_404(groups_for(request.user),pk=group_id)
    if request.method == "POST":
        form=ExpenseForm(request.POST,group=group)
        if form.is_valid():
            data=form.cleaned_data
            create_expense(group,data["paid_by"],data["description"],data["amount"],data["shared_by"])
            return redirect("group_detail",group_id=group.id)
    else:
        form = ExpenseForm(group=group)
    return render(request,"group/new_expense.html",{"form":form,"group":group})
   
@login_required 
def group_list(request):
    groups=groups_for(request.user)
    return render(request , "group/group_list.html",{"groups":groups})

@login_required
def group_detail(request,group_id):
    group= get_object_or_404(groups_for(request.user),pk=group_id)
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

    


