from django.http import JsonResponse
from .models import Usuario

# Create your views here.
def listar_usuarios(request):
    usuarios = Usuario.objects.all().values()
    return JsonResponse(list(usuarios), safe=False)

"""• Retornar usuário se existir
• Retornar erro 404 caso não exista
• Retornar erro 400 caso o id seja inválido"""

def buscar_usuario_por_id(request, id):
    try:
        usuario = Usuario.objects.get(id=id)
        return JsonResponse(usuario, safe=False)
    except Usuario.DoesNotExist:
        return JsonResponse({"error": "Usuário não encontrado"}, status=404)
    except ValueError:
        return JsonResponse({"error": "ID inválido"}, status=400)