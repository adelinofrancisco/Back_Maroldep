from ninja import Schema
from typing import Optional
from pydantic import EmailStr, Field

#, , ,, telefone, cliente_email
class ClienteSchema(Schema):
    numero_nif: str
    numero_inss: str
    email: str
    nome: str 
    senha: str | None
    telefone: str | None

class LoginSchema(Schema):
    email: str
    password: str

class ErrorSchema(Schema):
    error: str

class RedefinirSenhaSchema(Schema):
    new_password: str

class EmailSchema(Schema):
    email: str