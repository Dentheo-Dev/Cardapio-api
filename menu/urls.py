from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, ItemViewSet

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'itens', ItemViewSet, basename='item')

urlpatterns = [
    path('', include(router.urls)),
]
