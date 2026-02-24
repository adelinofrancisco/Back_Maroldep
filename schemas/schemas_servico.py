from ninja import Schema
from typing import Optional
from pydantic import EmailStr, Field

from ninja import Schema
from typing import Optional
from decimal import Decimal
from enum import Enum

from pydantic import Field

class ServicoSchema(Schema):
    nome: str = Field(..., title="Nome do Serviço", description="Nome do serviço oferecido.")
    descricao: Optional[str] = Field(None, title="Descrição", description="Descrição detalhada do serviço.")
    preco: Decimal = Field(..., title="Preço", description="Preço do serviço em moeda decimal.")
    plano: str= Field(..., title="Plano", description="Tipo de plano")

class RequisitarServicoSchema(Schema):
    seuNome: str = Field(..., title="Nome do Cliente", min_length=2, max_length=100)
    servico: Optional[str] = Field(None, title="Serviço Desejado")
    cidade: Optional[str] = Field(None, title="Cidade")
    municipio: Optional[str] = Field(None, title="Municipio")
    suaEmpresa: Optional[str] = Field(None, title="Área de Atuação")
    seuTelefone: Optional[str] = Field(None, title="Telefone", pattern=r"^\d{9,15}$")# Apenas números, de 9 a 15 dígitos
    seuEmail: Optional[EmailStr] = Field(None, title="E-mail Profissional")

    class Config:
        from_attributes = True  

