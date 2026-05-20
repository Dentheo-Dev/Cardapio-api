from rest_framework import serializers
from .models import Categoria, Item


class ItemSerializer(serializers.ModelSerializer):
    categoria_nome = serializers.CharField(source='categoria.nome', read_only=True)

    class Meta:
        model = Item
        fields = [
            'id', 'categoria', 'categoria_nome',
            'nome', 'descricao', 'preco',
            'foto_url', 'disponivel',
            'criado_em', 'atualizado_em',
        ]
        read_only_fields = ['criado_em', 'atualizado_em']


class CategoriaSerializer(serializers.ModelSerializer):
    itens = ItemSerializer(many=True, read_only=True)
    total_itens = serializers.IntegerField(source='itens.count', read_only=True)

    class Meta:
        model = Categoria
        fields = ['id', 'nome', 'ordem', 'total_itens', 'itens']


class CategoriaListSerializer(serializers.ModelSerializer):
    total_itens = serializers.IntegerField(source='itens.count', read_only=True)

    class Meta:
        model = Categoria
        fields = ['id', 'nome', 'ordem', 'total_itens']
