from rest_framework import permissions, viewsets
from commandes.models import Commande
from commandes.serializers import CommandeSerializer

class CommandeViewSet(viewsets.ModelViewSet):
    queryset = Commande.objects.all().order_by('-numCom')
    serializer_class = CommandeSerializer
    permission_classes = [permissions.IsAuthenticated]
