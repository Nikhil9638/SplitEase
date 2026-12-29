from django.contrib import admin
from .models import Group,Membership,Expense,Split
class MembershipInline(admin.TabularInline):
    model = Membership
    extra = 3
class GroupAdmin(admin.ModelAdmin):
    inlines=[MembershipInline]
class SplitInline(admin.TabularInline):
    model = Split
    extra = 3
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ["description","group","paid_by","amount"]
    inlines=[SplitInline]
    
admin.site.register(Group,GroupAdmin)
admin.site.register(Expense,ExpenseAdmin)