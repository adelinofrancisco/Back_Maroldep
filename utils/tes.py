from celery import shared_task 
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_verification_email(cliente_nome, verification_link, cliente_email, msg_link):
    send_mail(
        "Confirme seu e-mail",
        f"Olá {cliente_nome}, {msg_link}: {verification_link}",
        settings.DEFAULT_FROM_EMAIL,
        [cliente_email],
        fail_silently=False,
    )

#@shared_task
def send_email_for_operation():
    send_mail(
        "Solicitação de Serviço",
       f"""\
        Olá,

    Gostaria de solicitar um serviço conforme os detalhes abaixo:

    - Serviço desejado: 
    - Cidade: 
    - Área de atuação da empresa: 
    - E-mail profissional: 
    - Nome: 
    - Telefone com DDD: 

    Fico no aguardo do retorno com mais informações.

        Atenciosamente,
        """,
        "adelino.emiliano@adacapital.ao",     
        ["adelinoemilianoa@gmail.com"],
        fail_silently=False,
    )
send_email_for_operation()


@app.task
def enviar_email_confirmacao(email, nome):
    send_mail(
        'Confirmação de Candidatura',
        f'Olá {nome}, sua candidatura foi recebida com sucesso!',
        'seu_email@empresa.com',  # Remetente
        [email],  # Destinatário
        fail_silently=False,
    )