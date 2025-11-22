from django.urls import include, path
from rest_framework.routers import DefaultRouter
from utilisateurs.views import ClientViewSet, AgriculteurViewSet, AdministrateurViewSet, UserViewSet

router = DefaultRouter()
router.register(r'clients', ClientViewSet)
router.register(r'agriculteurs', AgriculteurViewSet)
router.register(r'administrateurs', AdministrateurViewSet)
router.register(r'utilisateurs', UserViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
