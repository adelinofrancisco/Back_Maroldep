from django.db import models

class CandidaturaTemporaria(models.Model):
    titulo_vaga = models.CharField(max_length=255)
    Primeiro_nome = models.CharField(max_length=255)
    Sobrenome = models.CharField(max_length=255)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    localizacao = models.CharField(max_length=255)
    formacao = models.CharField(max_length=255)
    escolaridade = models.CharField(max_length=255)
    ano_inicio = models.IntegerField()
    ano_termino = models.IntegerField()
    bi = models.FileField(upload_to="temporarias/")
    declaracao_certificado = models.FileField(upload_to="temporarias/")
    curriculum_vitae = models.FileField(upload_to="temporarias/")
    criado_em = models.DateTimeField(auto_now_add=True)
