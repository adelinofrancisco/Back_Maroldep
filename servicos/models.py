from django.db import models
from django.urls import reverse

class Servico(models.Model):
    nome = models.CharField(max_length=200, verbose_name="Nome do Serviço")
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço")
    plano = models.CharField( max_length=100, verbose_name="Plano" )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")

    class Meta:
        verbose_name = "Serviço"
        verbose_name_plural = "Serviços"
        ordering = ["preco"]

    def get_absolute_url(self):
        return reverse('pessoa-detail', args=[str(self.id)])

    def __str__(self):
        return f"{self.nome} ({self.get_plano_display()})"
