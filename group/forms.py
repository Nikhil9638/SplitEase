from django import forms 
from decimal import Decimal
from .models import Membership
class GroupForm(forms.Form):
    name=forms.CharField(max_length=100)
    members=forms.CharField(help_text="Name with commas: Nikhil ,Darshil,Deeti")
    def clean_members(self):
        names=[]
        for name in self.cleaned_data["members"].split(","):
            name=name.strip().title()
            if name=="":
                continue
            if name in names:
                raise forms.ValidationError("Name already in list")
            names.append(name)
        if len(names) < 2:
            raise forms.ValidationError("name is fewer then 2")
        
        return names 
class ExpenseForm(forms.Form):
    description=forms.CharField(max_length=200)
    amount=forms.DecimalField(max_digits=10,decimal_places=2,min_value=Decimal("0.01"))
    paid_by=forms.ModelChoiceField(queryset=Membership.objects.none())
    shared_by=forms.ModelMultipleChoiceField(
        queryset=Membership.objects.none(), widget = forms.CheckboxSelectMultiple)
    def __init__(self,*args,group,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields["paid_by"].queryset=group.membership_set.all()
        self.fields["shared_by"].queryset=group.membership_set.all()
    def clean_members(self):
        names=[]
        for name in self.cleaned_data["members"].split(","):
            name=name.strip().title()
            if name=="":
                continue
            if name in names:
                raise forms.ValidationError("Name already in list")
            names.append(name)
        if len(names) < 2:
            raise forms.ValidationError("name is fewer then 2")
        
        return names 
        
        
                  
            