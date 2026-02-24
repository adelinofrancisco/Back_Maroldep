from django.shortcuts import get_object_or_404
from ninja import Router

from schemas.schemas_servico import RequisitarServicoSchema
from utils.send_email_task import send_email_for_operation
from schemas.schemas_servico import ServicoSchema
from servicos.models import Servico


# Routers
servico_router = Router()
solicitar_router = Router()

@servico_router.post("/", response=ServicoSchema)
def criar_servico(request, data: ServicoSchema):
    servico = Servico.objects.create(**data.dict())
    return servico

@servico_router.get("/", response=list[ServicoSchema])
def listar_servicos(request):
    return Servico.objects.all()

@servico_router.get("/{servico_id}", response=ServicoSchema)
def listar_servico(request, servico_id: int):
    return get_object_or_404(Servico, id=servico_id)

@servico_router.put("/{servico_id}", response=ServicoSchema)
def atualizar_servico(request, servico_id: int, data: ServicoSchema):
    """Atualiza um servico existente"""
    servico = get_object_or_404(Servico, id=servico_id)
    servico.save()
    return servico

@servico_router.delete("/{servico_id}")
def deletar_servico(request, servico_id: int):
    """Deleta um cliente pelo ID"""
    servico = get_object_or_404(Servico, id=servico_id)
    servico.delete()
    return {"success": f"Cliente {servico_id} deletado com sucesso"}


@solicitar_router.post("/", response={200: dict, 400: dict})
def solicitar_servicos(request, data: RequisitarServicoSchema):   
    """Cria um novo cliente e envia e-mail de verificação"""
# Chamar a função de envio assíncrono
    send_email_for_operation.delay(
        cliente_nome=data.seuNome,
        servico=data.servico,
        cidade=data.cidade,
        municipio=data.municipio,
        area_atuacao=data.suaEmpresa,
        telefone=data.seuTelefone,
        cliente_email=data.seuEmail
    )   
    return 200, {"message": "Servico requisitado com sucesso por favor aguarde pelo nosso contacto."}
