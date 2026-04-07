from django.db import models

class Tarefa(models.Model):

    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    prioridade = models.CharField(max_length=20)
    status = models.CharField(max_length=20)

    data_entrega = models.DateField()

    def __str__(self):
        return self.titulo