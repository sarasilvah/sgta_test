from django.http import JsonResponse
from .models import Tarefa


# Exercício 2
# Buscar tarefas por prioridade
# Exemplo:
# /api/tarefas/prioridade/URGENTE/
# /api/tarefas/prioridade/NAO_URGENTE/
def tarefas_por_prioridade(request, prioridade):
    tarefas = Tarefa.objects.filter(prioridade=prioridade)
    dados = list(tarefas.values())
    return JsonResponse(dados, safe=False)


# Exercício 3
# Buscar tarefa por id
# Exemplo:
# /api/tarefas/1/
def tarefa_por_id(request, id):
    try:
        tarefa = Tarefa.objects.get(id=id)

        dados = {
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "prioridade": tarefa.prioridade,
            "status": tarefa.status,
        }

        return JsonResponse(dados)

    except Tarefa.DoesNotExist:
        return JsonResponse({"erro": "Tarefa não encontrada"}, status=404)


# Exercício 4
# Listar tarefas com:
# status = ABERTA
# prioridade = URGENTE
def tarefas_urgentes_abertas(request):
    tarefas = Tarefa.objects.filter(
        status="ABERTA",
        prioridade="URGENTE"
    )
    dados = list(tarefas.values())
    return JsonResponse(dados, safe=False)


# Exercício 6
# Buscar tarefas por palavra no título
# Exemplo:
# /api/tarefas/busca/prova/
def buscar_tarefas(request, palavra):
    tarefas = Tarefa.objects.filter(titulo__icontains=palavra)
    dados = list(tarefas.values())
    return JsonResponse(dados, safe=False)

from django.utils import timezone

def tarefas_atrasadas(request):
    hoje = timezone.now().date()

    tarefas = Tarefa.objects.filter(
        data_entrega__lt=hoje
    ).exclude(status="CONCLUIDA")

    dados = list(tarefas.values())
    return JsonResponse(dados, safe=False)