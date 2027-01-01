from rest_framework import viewsets
from .serializers import GroupSerializer
from .services import groups_for
class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = GroupSerializer
    def get_queryset(self):
        return groups_for(self.request.user)
    