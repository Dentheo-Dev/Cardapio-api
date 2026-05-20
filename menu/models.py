from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    ordem = models.PositiveSmallIntegerField(default=0, help_text='Ordem de exibição no cardápio')

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['ordem', 'nome']

    def __str__(self):
        return self.nome


class Item(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='itens')
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    foto_url = models.URLField(blank=True, help_text='Cole aqui o link da imagem (ex: https://...)')
    disponivel = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Item'
        verbose_name_plural = 'Itens'
        ordering = ['categoria__ordem', 'nome']

    def __str__(self):
        return f'{self.nome} — {self.categoria}'
