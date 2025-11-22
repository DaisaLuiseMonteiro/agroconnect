from django.urls import include, path
from rest_framework.routers import DefaultRouter
from produits.views import ProduitViewSet

router = DefaultRouter()
router.register(r'produits', ProduitViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
