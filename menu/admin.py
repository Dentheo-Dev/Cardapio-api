from django.contrib import admin
from .models import Categoria, Item


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ordem', 'total_itens')
    ordering = ('ordem', 'nome')

    def total_itens(self, obj):
        return obj.itens.count()
    total_itens.short_description = 'Itens'


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco', 'disponivel', 'criado_em')
    list_filter = ('categoria', 'disponivel')
    search_fields = ('nome', 'descricao')
    list_editable = ('disponivel',)
    readonly_fields = ('criado_em', 'atualizado_em')
