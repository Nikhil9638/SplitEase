from rest_framework import serializers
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
        
        