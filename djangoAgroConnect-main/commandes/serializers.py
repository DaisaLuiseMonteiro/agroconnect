from rest_framework import serializers
from commandes.models import Commande

class CommandeSerializer(serializers.HyperlinkedModelSerializer):
    montant_calcule = serializers.SerializerMethodField()
    produits = serializers.SerializerMethodField()

    class Meta:
        model = Commande
        fields = ['url', 'numCom', 'dateCom', 'statut', 'montantCom', 'client', 'admin', 'montant_calcule', 'produits']

    def get_montant_calcule(self, obj):
        # Logique pour calculer le montant
        return obj.montantCom  # Placeholder

    def get_produits(self, obj):
        return [detail.produit.id for detail in obj.details.all()]
