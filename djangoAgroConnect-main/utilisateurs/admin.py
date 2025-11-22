from django.contrib import admin
from utilisateurs.models import User, Client, Agriculteur, Administrateur

admin.site.register(User)
admin.site.register(Client)
admin.site.register(Agriculteur)
admin.site.register(Administrateur)
