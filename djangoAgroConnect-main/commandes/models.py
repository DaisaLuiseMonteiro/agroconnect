from django.db import models
from utilisateurs.models import Client, Administrateur
from produits.models import Produit

class Commande(models.Model):
    numCom = models.AutoField(primary_key=True)
    dateCom = models.DateField(auto_now_add=True)
    statut = models.CharField(max_length=50, default="En attente")
    montantCom = models.FloatField()
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="commandes")
    admin = models.ForeignKey(Administrateur, on_delete=models.SET_NULL, null=True, blank=True, related_name="commandes")

    def valider(self):
        self.statut = "Validée"
        self.save()

    def modifier(self, statut):
        self.statut = statut
        self.save()

    def annuler(self):
        self.statut = "Annulée"
        self.save()


class Details(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name="commandes_details")
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name="commandes_details_set")
    quantite = models.IntegerField()

    def ajouter(self):
        self.save()

    def supprimer(self):
        self.delete()

    def modifier_quantite(self, nouvelle_quantite):
        self.quantite = nouvelle_quantite
        self.save()
