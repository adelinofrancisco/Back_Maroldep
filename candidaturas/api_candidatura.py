from ninja import Router, File, Form
from ninja.files import UploadedFile
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from django.conf import settings
from django.shortcuts import render

from .models import CandidaturaTemporaria
from utils.send_email_task import send_verification_email, send_candidatura_para_empresa  # <- função para empresa
import os


candidatura_router = Router()


@candidatura_router.post(
    "/candidatar/", 
    response={200: dict},
    
)
def candidatar(
    request,
    titulo_vaga: str = Form(...),
    Primeiro_nome: str = Form(...),
    Sobrenome: str = Form(...),
    email: str = Form(...),
    telefone: str = Form(...),
    localizacao: str = Form(...),
    formacao: str = Form(...),
    escolaridade: str = Form(...),
    ano_inicio: int = Form(...),
    ano_termino: int = Form(...),
    bi: UploadedFile = File(...),
    declaracao_certificado: UploadedFile = File(...),
    curriculum_vitae: UploadedFile = File(...),
):
   

    candidatura = CandidaturaTemporaria.objects.create(
        titulo_vaga=titulo_vaga,
        Primeiro_nome=Primeiro_nome,
        Sobrenome=Sobrenome,
        email=email,
        telefone=telefone,
        localizacao=localizacao,
        formacao=formacao,
        escolaridade=escolaridade,
        ano_inicio=ano_inicio,
        ano_termino=ano_termino,
        bi=bi,
        declaracao_certificado=declaracao_certificado,
        curriculum_vitae=curriculum_vitae,
    )

    serializer = URLSafeTimedSerializer(settings.SECRET_KEY)
    token = serializer.dumps(str(candidatura.id), salt="email-confirmation")
    verification_link = f"https://api.v1.maroldep.ao/api/candidaturas/confirmar-email/{token}"

    send_verification_email.delay(
        f"{Primeiro_nome} {Sobrenome}",
        verification_link,
        email,
        "Clique no link para confirmar seu e-mail"
    )

    return {"message": "Verifique seu e-mail para confirmar sua candidatura."}


@candidatura_router.get(
    "/confirmar-email/{token}",
    response={200: dict, 400: dict},
)
def confirmar_email(request, token: str):
    serializer = URLSafeTimedSerializer(settings.SECRET_KEY)
    try:
        candidatura_id = serializer.loads(token, salt="email-confirmation", max_age=3600)
        try:
            candidatura = CandidaturaTemporaria.objects.get(id=candidatura_id)
        except CandidaturaTemporaria.DoesNotExist:
            return render(
                request,
                "response.html",
                {"success": False, "message": "Candidatura não encontrada ou já processada."}
            )

        # Enviar para a empresa
        send_candidatura_para_empresa.delay(
            nome=f"{candidatura.Primeiro_nome} {candidatura.Sobrenome}",
            email=candidatura.email,
            telefone=candidatura.telefone,
            bi_path=candidatura.bi.path,
            cert_path=candidatura.declaracao_certificado.path,
            cv_path=candidatura.curriculum_vitae.path,
            localizacao=candidatura.localizacao,
            formacao=candidatura.formacao,
            escolaridade=candidatura.escolaridade,
            ano_inicio=candidatura.ano_inicio,
            ano_termino=candidatura.ano_termino,
            titulo_vaga=candidatura.titulo_vaga
        )

        # Guardar schema antes de deletar
        schema_response = candidatura

        # Apagar após envio (opcional)
        candidatura.delete()

        return render(
            request,
            "response.html",
            {"success": True, "message": "Candidatura enviada com sucesso."}
        )

    except (BadSignature, SignatureExpired):
        return render(
            request,
            "response.html",
            {"success": False, "message": "Token inválido ou expirado."}
        )
