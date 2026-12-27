from django.shortcuts import render,get_object_or_404
# Create your views here.
from django.http import HttpResponse,Http404
GROUPS = {1:"Goa trip", 2: "Manali trip"}
def group_list(request):
    name = ",".join(GROUPS.values())
    return HttpResponse(f"My groups: {name}")

def group_detail(request,group_id):
    if group_id not in GROUPS:
        raise Http404("group not found")
    group_name=GROUPS[group_id]
    return HttpResponse(f"{group_id}|{group_name}")


