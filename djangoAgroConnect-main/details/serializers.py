from rest_framework import serializers
from details.models import Details

class DetailsSerializer(serializers.HyperlinkedModelSerializer):
    sous_total = serializers.SerializerMethodField()
    stock_disponible = serializers.SerializerMethodField()

    class Meta:
        model = Details
        fields = ['url', 'commande', 'produit', 'quantite', 'sous_total', 'stock_disponible']

    def get_sous_total(self, obj):
        return obj.calculer_sous_total()

    def get_stock_disponible(self, obj):
        return obj.verifier_stock()
