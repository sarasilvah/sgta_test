from django.urls import path
from .views import (
    tarefas_por_prioridade,
    tarefa_por_id,
    tarefas_urgentes_abertas,
    buscar_tarefas,
    tarefas_atrasadas,
)

urlpatterns = [
    path("prioridade/<str:prioridade>/", tarefas_por_prioridade),
    path("urgentes-abertas/", tarefas_urgentes_abertas),
    path("busca/<str:palavra>/", buscar_tarefas),
    path("<int:id>/", tarefa_por_id),
    path("atrasadas/", tarefas_atrasadas),
]