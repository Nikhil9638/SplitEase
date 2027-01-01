from rest_framework import serializers
from decimal import Decimal
from .models import Expense,Group,Membership
class MembershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membership
        fields=["id","name"]
class GroupSerializer(serializers.ModelSerializer):
    members=MembershipSerializer(source="membership_set",many=True,read_only=True)
    class Meta:
        model = Group
        fields=["id","name","members"]
class ExpenseSerializer(serializers.ModelSerializer):
    amount = serializers.DecimalField(max_digits=10,decimal_places=2,min_value=Decimal("0.01"))
    shared_by = serializers.PrimaryKeyRelatedField(
        queryset=Membership.objects.all(),many=True,write_only=True,allow_empty=False)
    class Meta:
        model = Expense
        fields =["id","description","amount","paid_by","shared_by"]
    def validate(self, data):
        group = self.context["group"]
        for member in [data["paid_by"]] +data["shared_by"]:
            if member.group != group:
                raise serializers.ValidationError("Everyone must be in this group")
        return data
        
        