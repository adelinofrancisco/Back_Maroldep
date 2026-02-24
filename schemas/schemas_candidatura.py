from ninja import Schema
from pydantic import Field

class CandidaturaTemporariaSchema(Schema):
    titulo_vaga: str = Field(..., title="Título da Vaga", description="Título da vaga para a qual o candidato está se candidatando.")
    Primeiro_nome: str = Field(..., title="Primeiro Nome", description="Primeiro nome do candidato.")
    Sobrenome: str = Field(..., title="Sobrenome", description="Sobrenome do candidato.")
    email: str = Field(..., title="E-mail", description="E-mail do candidato.")
    telefone: str = Field(..., title="Telefone", description="Telefone do candidato.")
    localizacao: str = Field(..., title="Localização", description="Localização do candidato.")
    formacao: str = Field(..., title="Formação", description="Formação do candidato.")
    escolaridade: str = Field(..., title="Escolaridade", description="Escolaridade do candidato.")
    ano_inicio: int = Field(..., title="Ano de Início", description="Ano de início da formação.")
    ano_termino: int = Field(..., title="Ano de Término", description="Ano de término da formação.")
    bi: str = Field(..., title="Bilhete de Identidade", description="Bilhete de identidade do candidato.")
    declaracao_certificado: str = Field(..., title="Declaração de Certificado", description="Declaração de certificado do candidato.")
    curriculum_vitae: str = Field(..., title="Curriculum Vitae", description="Curriculum vitae do candidato.")
    criado_em: str = Field(..., title="Criado Em", description="Data de criação da candidatura.")
