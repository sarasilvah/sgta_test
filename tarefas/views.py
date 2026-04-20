from django.http import JsonResponse
from .models import Tarefa, Usuario

"""Modificar a função: listar_tarefas
Para incluir o nome do usuário responsável na resposta (quando existir)."""


def listar_tarefas(request):
    tarefas = Tarefa.objects.all().values()
    for tarefa in tarefas:
        if tarefa["usuario_responsavel"]:
            tarefa["usuario_responsavel"] = Usuario.objects.get(id=tarefa["usuario_responsavel"]).nome
    return JsonResponse(list(tarefas), safe=False)

#extra
def listar_tarefas_abertas(request):
    tarefas = Tarefa.objects.filter(status="ABERTA").values()
    for tarefa in tarefas:
        if tarefa["usuario_responsavel"]:
            tarefa["usuario_responsavel"] = Usuario.objects.get(id=tarefa["usuario_responsavel"]).nome
    return JsonResponse(list(tarefas), safe=False)