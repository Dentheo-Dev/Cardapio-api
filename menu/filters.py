import django_filters
from .models import Item


class ItemFilter(django_filters.FilterSet):
    preco_min = django_filters.NumberFilter(field_name='preco', lookup_expr='gte')
    preco_max = django_filters.NumberFilter(field_name='preco', lookup_expr='lte')
    categoria = django_filters.NumberFilter(field_name='categoria__id')
    categoria_nome = django_filters.CharFilter(field_name='categoria__nome', lookup_expr='icontains')

    class Meta:
        model = Item
        fields = ['categoria', 'categoria_nome', 'disponivel', 'preco_min', 'preco_max']
