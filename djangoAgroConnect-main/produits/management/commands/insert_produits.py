from django.core.management.base import BaseCommand
from utilisateurs.models import User, Agriculteur
from produits.models import Produit

class Command(BaseCommand):
    help = 'Insère deux produits de test dans la base de données'

    def handle(self, *args, **options):
        # Créer un utilisateur agriculteur si nécessaire
        user, created = User.objects.get_or_create(
            email='agriculteur@test.com',
            defaults={
                'username': 'agriculteur',
                'nom': 'Dupont',
                'prenom': 'Jean',
                'telephone': '0123456789',
                'role': 'agriculteur',
                'password': 'password123'  # Note: utiliser set_password en production
            }
        )
        if created:
            user.set_password('password123')
            user.save()

        agriculteur, created = Agriculteur.objects.get_or_create(user=user)

        # Créer deux produits
        produit1 = Produit.objects.create(
            prix_unitaire=5.50,
            description='Pommes rouges bio',
            categorie='fruit',
            agriculteur=agriculteur,
            stock=100
        )

        produit2 = Produit.objects.create(
            prix_unitaire=3.20,
            description='Carottes fraîches',
            categorie='legume',
            agriculteur=agriculteur,
            stock=50
        )

        self.stdout.write(self.style.SUCCESS('Deux produits ont été insérés avec succès.'))
