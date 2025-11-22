from rest_framework import serializers
from utilisateurs.models import User, Client, Agriculteur, Administrateur

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'email', 'nom', 'prenom', 'adresse', 'role', 'telephone']

class ClientSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Client
        fields = ['url', 'user']

class AgriculteurSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Agriculteur
        fields = ['url', 'user']

class AdministrateurSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Administrateur
        fields = ['url', 'user']
