from rest_framework import permissions, viewsets
from utilisateurs.models import Client, Agriculteur, Administrateur, User
from utilisateurs.serializers import ClientSerializer, AgriculteurSerializer, AdministrateurSerializer, UserSerializer

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all().order_by('-id')
    serializer_class = ClientSerializer
    permission_classes = [permissions.IsAuthenticated]

class AgriculteurViewSet(viewsets.ModelViewSet):
    queryset = Agriculteur.objects.all().order_by('-id')
    serializer_class = AgriculteurSerializer
    permission_classes = [permissions.IsAuthenticated]

class AdministrateurViewSet(viewsets.ModelViewSet):
    queryset = Administrateur.objects.all().order_by('-id')
    serializer_class = AdministrateurSerializer
    permission_classes = [permissions.IsAuthenticated]

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('-id')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

