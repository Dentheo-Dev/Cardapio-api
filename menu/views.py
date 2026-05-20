from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Categoria, Item
from .serializers import CategoriaSerializer, CategoriaListSerializer, ItemSerializer
from .filters import ItemFilter


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['nome']
    ordering_fields = ['nome', 'ordem']

    def get_serializer_class(self):
        if self.action == 'list':
            return CategoriaListSerializer
        return CategoriaSerializer

    def get_permissions(self):
        if self.action in ('list', 'retrieve'):
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    @action(detail=True, methods=['get'], url_path='itens')
    def itens(self, request, pk=None):
        """Retorna os itens de uma categoria, com filtro de disponibilidade."""
        categoria = self.get_object()
        disponivel = request.query_params.get('disponivel')
        qs = categoria.itens.all()
        if disponivel is not None:
            qs = qs.filter(disponivel=disponivel.lower() in ('true', '1'))
        serializer = ItemSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.select_related('categoria').all()
    serializer_class = ItemSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ItemFilter
    search_fields = ['nome', 'descricao']
    ordering_fields = ['nome', 'preco', 'criado_em']

    def get_permissions(self):
        if self.action in ('list', 'retrieve'):
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
