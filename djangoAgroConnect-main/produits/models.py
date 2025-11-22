from django.db import models
from utilisateurs.models import Agriculteur

class Produit(models.Model):
    CATEGORIES = [
        ('fruit', 'Fruit'),
        ('legume', 'Légume'),
        ('cereale', 'Céréale'),
    ]

    id = models.AutoField(primary_key=True)
    nom = models.TextField()
    prix_unitaire = models.FloatField()
    description = models.TextField()
    categorie = models.CharField(max_length=20, choices=CATEGORIES)
    agriculteur = models.ForeignKey(Agriculteur, on_delete=models.CASCADE, related_name="produits")
    stock = models.IntegerField(default=0)

    def ajouter(self):
        self.save()

    def supprimer(self):
        self.delete()

    def rechercher(self, mot_cle):
        return Produit.objects.filter(description__icontains=mot_cle)