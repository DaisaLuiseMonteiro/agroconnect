from rest_framework import serializers
from utilisateurs.models import User, Client, Agriculteur, Administrateur
from produits.models import Produit
from commandes.models import Commande
from details.models import Details


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'email', 'nom', 'prenom', 'adresse', 'role', 'telephone']
        
    def validate_email(self, value):
        import re
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, value):
            raise serializers.ValidationError("Format d'email invalide.")
        
        if User.objects.filter(email=value).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError("Cet email est déjà utilisé.")
        return value.lower()
    
    def validate_nom(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Le nom doit contenir au moins 2 caractères.")
        if not value.replace(' ', '').replace('-', '').isalpha():
            raise serializers.ValidationError("Le nom ne peut contenir que des lettres, espaces et tirets.")
        return value.strip().title()
    
    def validate_prenom(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Le prénom doit contenir au moins 2 caractères.")
        if not value.replace(' ', '').replace('-', '').isalpha():
            raise serializers.ValidationError("Le prénom ne peut contenir que des lettres, espaces et tirets.")
        return value.strip().title()
    
    def validate_telephone(self, value):
        import re
        if not value:
            return value
            
        phone_regex = r'^(\+77|78|70|76|75)?[0-9]{7}$'
        clean_phone = re.sub(r'[\s\-\(\)]', '', value)
        
        if not re.match(phone_regex, clean_phone):
            raise serializers.ValidationError(
        "Format de téléphone invalide. "
        "Le numéro doit commencer par 77, 78, 70, 76 ou 75 et contenir 9 chiffres au total."            )
        
        if clean_phone.startswith('+221'):
            return clean_phone
        elif clean_phone.startswith('221'):
            return f'+{clean_phone}'
        else:
            return f'+221{clean_phone}'
    
    def validate_role(self, value):
        roles_valides = ['client', 'agriculteur', 'administrateur']
        if value.lower() not in roles_valides:
            raise serializers.ValidationError(f"Rôle invalide. Rôles acceptés : {', '.join(roles_valides)}")
        return value.lower()
    
    def validate_adresse(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("L'adresse doit contenir au moins 5 caractères.")
        return value.strip()
    
    def validate(self, data):
        if 'nom' in data and 'prenom' in data:
            if data['nom'].lower() == data['prenom'].lower():
                raise serializers.ValidationError("Le nom et le prénom ne peuvent pas être identiques.")
        
        return data


class ClientSerializer(serializers.HyperlinkedModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Client
        fields = ['url', 'user']


class AgriculteurSerializer(serializers.HyperlinkedModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Agriculteur
        fields = ['url', 'user']


class AdministrateurSerializer(serializers.HyperlinkedModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Administrateur
        fields = ['url', 'user']


class ProduitSerializer(serializers.HyperlinkedModelSerializer):
    agriculteur = AgriculteurSerializer(read_only=True)
    
    class Meta:
        model = Produit
        fields = ['url', 'prix_unitaire', 'description', 'categorie', 'agriculteur', 'stock']
        
    def validate_prix_unitaire(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le prix unitaire doit être positif.")
        return value
        
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Le stock ne peut pas être négatif.")
        return value


class CommandeSerializer(serializers.HyperlinkedModelSerializer):
    client = ClientSerializer(read_only=True)
    admin = AdministrateurSerializer(read_only=True)
    
    class Meta:
        model = Commande
        fields = ['url', 'numCom', 'dateCom', 'statut', 'montantCom', 'client', 'admin', 'produits']
        read_only_fields = ['numCom', 'dateCom']
        
    def validate_montantCom(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le montant de la commande doit être positif.")
        return value


class DetailsSerializer(serializers.HyperlinkedModelSerializer):
    commande = CommandeSerializer(read_only=True)
    produit = ProduitSerializer(read_only=True)
    
    class Meta:
        model = Details
        fields = ['url', 'commande', 'produit', 'quantite']
        
    def validate_quantite(self, value):
        if value <= 0:
            raise serializers.ValidationError("La quantité doit être positive.")
        return value