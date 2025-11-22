from rest_framework import serializers
from produits.models import Produit

class ProduitSerializer(serializers.HyperlinkedModelSerializer):
    total_vendu = serializers.SerializerMethodField()
    est_en_stock = serializers.SerializerMethodField()

    class Meta:
        model = Produit
        fields = ['url', 'prix_unitaire', 'description', 'categorie', 'agriculteur', 'stock', 'total_vendu', 'est_en_stock']

    def get_total_vendu(self, obj):
        # Logique pour calculer le total vendu
        return 0  # Placeholder

    def get_est_en_stock(self, obj):
        quantite_demandee = self.context.get('quantite_demandee', 0)
        return obj.stock >= quantite_demandee
