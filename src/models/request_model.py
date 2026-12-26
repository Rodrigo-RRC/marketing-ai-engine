# request_model.py - confere os dados do formulário antes de gastar uma chamada de IA.

from pydantic import BaseModel, ConfigDict, Field


class ContentRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)  # tira espaços das pontas

    idioma: str
    tema: str = Field(min_length=3)
    plataforma: str
    tom: str
    publico: str
    tamanho: str
    objetivo: str
    palavras: str = ""
    cta: bool = False
    hashtags: bool = False
    emojis: bool = False
