from django.shortcuts import render,get_object_or_404
# Create your views here.
from django.http import HttpResponse,Http404

import group
from .models import Group,Membership,Expense
def group_list(request):
    groups = Group.objects.all()
    return render(request , "group/group_list.html",{"groups":groups})


def group_detail(request,group_id):
    group= get_object_or_404(Group,pk=group_id)
    expenses = group.expense_set.all()
    return render(request,"group/group_detail.html",{"group":group,"expenses":expenses})

    


