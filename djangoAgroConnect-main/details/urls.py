from django.urls import include, path
from rest_framework.routers import DefaultRouter
from details.views import DetailsViewSet

router = DefaultRouter()
router.register(r'details', DetailsViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
