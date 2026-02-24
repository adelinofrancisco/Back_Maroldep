from celery import shared_task 
from django.core.mail import send_mail

from django.core.mail import EmailMessage
from django.conf import settings

@shared_task
def send_verification_email(cliente_nome, verification_link, cliente_email, msg_link):
    send_mail(
        "Confirme seu e-mail",
        f"Olá {cliente_nome}, {msg_link}: {verification_link}",
        "comercial@maroldep.ao",
        [cliente_email],
        fail_silently=False,
    )

#http://localhost:8000/staticfiles/img/logo_maroldep.jpeg
@shared_task
def send_email_for_operation(cliente_nome, servico, cidade, municipio, area_atuacao, telefone, cliente_email):
    image_url = "http://localhost:8000/staticfiles/img/logo_maroldep.jpeg"
    email_subject = "📌  Solicitação de Serviço"

    email_body = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #ffffff;
            color: #333;
            padding: 20px;
        }}
        .container {{
            max-width: 600px;
            margin: 0 auto;
            background-size: contain;
            border: 2px solid #d32f2f;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0px 4px 8px rgba(0, 0, 0, 0.1);
            position: relative;
        }}
        .overlay {{
            background: rgba(255, 255, 255, 0.85);
            padding: 20px;
            border-radius: 6px;
        }}
        .header {{
            background-color: #d32f2f;
            color: white;
            text-align: center;
            padding: 15px;
            font-size: 20px;
            border-radius: 6px 6px 0 0;
            margin-bottom: 10px;
            
        }}
        img {{
            max-width: 40%;
            height: auto;
            margin-top: 15px;
         
        }}
        .imgPosition{{
            text-align: center;
            margin: 0 auto;
        }}
        .footer {{
            margin-top: 15px;
            font-size: 12px;
            color: #555;
            text-align: center;
        }}
        .highlight {{
            color: #d32f2f;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="overlay">
            <div class="header">
                📌 Solicitação de Serviço
            </div>
            <p>Olá! Sou {cliente_nome}, gostaria de solicitar um serviço conforme os detalhes abaixo:</p>
            <ul>
                <li><b>Serviço desejado:</b> <span class="highlight">{servico}</span></li>
                <li><b>Cidade:</b> {cidade}</li>
                <li><b>Município:</b> {municipio}</li>
                <li><b>Área de atuação:</b> {area_atuacao}</li>
                <li><b>E-mail profissional:</b> {cliente_email}</li>
                <li><b>Telefone:</b> {telefone}</li>
            </ul>
            <p>Estarei aguardando do retorno com mais informações.</p>
            <p>Atenciosamente,<br> <b>{cliente_nome}</b></p>
            <!-- Imagem externa hospedada no EC2 -->
            <div class="imgPosition">
                <img src="{image_url}" alt="Logo">
            </div>
            <div class="footer">
                © MarolDep | Todos os direitos reservados.
            </div>
        </div>
    </div>
</body>
</html>
"""


    send_mail(
    email_subject,
    "",
    cliente_email,
    ["comercial@maroldep.ao"],
    fail_silently=False,
    html_message=email_body,
    )

@shared_task
def send_verification_email(nome, link, email_destino, assunto):
    corpo = f"Olá {nome},\n\nClique no link para confirmar sua candidatura:\n{link}"
    email_destino = EmailMessage(assunto, corpo, from_email="", to=[email_destino])
    email_destino.send()

 
@shared_task
def send_candidatura_para_empresa(
    nome, email, telefone, bi_path, cert_path, cv_path, localizacao,
    formacao, escolaridade, ano_inicio, ano_termino, titulo_vaga 
    ):
    bi = bi_path.split("/")
    cert = cert_path.split("/")
    cv = cv_path.split("/")
    corpo = f"""
    Olá, uma nova candidatura foi recebida com os seguintes detalhes:
    Nome: {nome}
    E-mail: {email}
    Telefone: {telefone}
    Localização: {localizacao}
    Formação: {formacao}
    Escolaridade: {escolaridade}
    Ano de Início: {ano_inicio}
    Ano de Término: {ano_termino}
    Título da Vaga: {titulo_vaga}
    
    Os seguintes documentos foram anexados:
    BI: {bi[5]}
    Certificado: {cert[5]}
    Currículo: {cv[5]}

            © MarolDep | Todos os direitos reservados.
    """

    email_mensagen = EmailMessage(
        f"Nova Candidatura Confirmada, vaga: {titulo_vaga}",
        corpo,
        from_email=email,
        to=["recrutamento@maroldep.ao"]
    )

    email_mensagen.attach_file(bi_path)
    email_mensagen.attach_file(cert_path)
    email_mensagen.attach_file(cv_path)

    email_mensagen.send()
