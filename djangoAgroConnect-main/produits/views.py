from rest_framework import permissions, viewsets
from produits.models import Produit
from produits.serializers import ProduitSerializer


class ProduitViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows produits to be viewed or edited.
    """
    queryset = Produit.objects.all().order_by('-id')  
    serializer_class = ProduitSerializer
    # permission_classes = [permissions.IsAuthenticated]