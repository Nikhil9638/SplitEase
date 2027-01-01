from logic import settle_up
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import GroupSerializer, ExpenseSerializer
from .services import groups_for, create_expense, get_group_balances


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = GroupSerializer

    def get_queryset(self):
        return groups_for(self.request.user)

    @action(detail=True, methods=["get", "post"])
    def expenses(self, request, pk=None):
        group = self.get_object()
        if request.method == "POST":
            serializer = ExpenseSerializer(data=request.data, context={"group": group})
            serializer.is_valid(raise_exception=True)
            data = serializer.validated_data
            expense = create_expense(group, data["paid_by"], data["description"], data["amount"], data["shared_by"])
            return Response(ExpenseSerializer(expense).data, status=201)
        expenses = group.expense_set.all()
        return Response(ExpenseSerializer(expenses, many=True).data)

    @action(detail=True)
    def balances(self, request, pk=None):
        group = self.get_object()
        balances = get_group_balances(group)
        result = []
        for member, amount in balances.items():
            result.append({"name": member.name, "amount": str(amount)})
        payments = []
        if balances and sum(balances.values()) == 0:
            for giver, taker, amount in settle_up(balances):
                payments.append({"from": giver.name, "to": taker.name, "amount": str(amount)})
        return Response({"balances": result, "payments": payments})