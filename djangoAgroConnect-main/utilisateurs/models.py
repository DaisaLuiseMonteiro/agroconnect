from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

class User(AbstractUser):
    groups = models.ManyToManyField(Group, verbose_name='groups', blank=True, related_name='custom_users', related_query_name='custom_user')
    user_permissions = models.ManyToManyField(Permission, verbose_name='user permissions', blank=True, related_name='custom_user_permissions', related_query_name='custom_user')
    nom = models.CharField(max_length=255, blank=True, null=True)
    prenom = models.CharField(max_length=255, blank=True, null=True)
    adresse = models.CharField(max_length=255, blank=True, null=True)
    telephone = models.CharField(max_length=20, unique=True)
    role = models.CharField(
        max_length=20,
        choices=[('agriculteur', 'Agriculteur'),
                 ('client', 'Client'),
                 ('admin', 'Administrateur')]
    )
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def modifier(self):
        pass

    def supprimer(self):
        self.delete()

    def rechercher(self):
        pass


class Agriculteur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="agriculteur")

    def ajouter_produit(self, produit):
        produit.save()

    def supprimer_produit(self, produit):
        produit.delete()


class Client(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="client")

    def faire_une_commande(self, commande):
        commande.save()


class Administrateur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="admin")

    def valider_commande_sous_production(self, commande):
        commande.statut = "Validée"
        commande.save()
