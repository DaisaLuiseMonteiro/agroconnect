from django.db import models
from commandes.models import Commande
from produits.models import Produit

class Details(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name="details")
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.IntegerField()

    def calculer_sous_total(self):
        return self.quantite * self.produit.prix_unitaire

    def __str__(self):
        return f"Detail: {self.produit.description} x {self.quantite}"

    def verifier_stock(self):
        return self.quantite <= self.produit.stock
