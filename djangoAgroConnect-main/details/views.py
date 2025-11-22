from rest_framework import permissions, viewsets
from details.models import Details
from details.serializers import DetailsSerializer

class DetailsViewSet(viewsets.ModelViewSet):
    queryset = Details.objects.all().order_by('-id')
    serializer_class = DetailsSerializer
    permission_classes = [permissions.IsAuthenticated]
