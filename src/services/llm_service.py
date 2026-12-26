# llm_service.py - conversa com a IA. Funciona com qualquer empresa que aceite o formato da OpenAI.

import re  # tira marcas de formatação que sobrarem

from langchain_openai import ChatOpenAI

REGRAS = """Você é um redator de marketing para pequenos negócios.

REGRAS:
1. Escreva como uma pessoa experiente: frases claras, sem clichês e sem enrolação.
2. NÃO invente: nada de números, preços, pesquisas, fontes, prêmios ou depoimentos que não estejam no pedido.
3. Se faltar uma informação importante (preço, endereço, telefone), deixe entre colchetes. Ex.: [seu WhatsApp].
4. Não prometa resultado garantido. Em saúde, não prometa cura.
5. Texto simples: sem Markdown, sem HTML, sem asteriscos. Emojis são permitidos quando o pedido mandar usar.
6. Devolva só o texto pronto, sem explicar o que fez."""


def gerar_texto(pedido, config):
    """Manda as regras e o pedido. "config" traz a chave, o endereço e o modelo do visitante."""
    ajustes = {}
    if "groq.com" in config["base_url"]:
        ajustes["reasoning_effort"] = "low"  # "pensa" pouco: gasta menos do limite grátis
        ajustes["max_tokens"] = 3000         # cabe no limite por minuto do plano grátis
    ia = ChatOpenAI(api_key=config["chave"], base_url=config["base_url"], model=config["modelo"], **ajustes)
    texto = ia.invoke([("system", REGRAS), ("human", pedido)]).text
    texto = texto.replace("**", "")                       # negrito que a IA às vezes insiste em usar
    texto = re.sub(r"(?m)^#{1,6}\s+", "", texto)          # "## Título" vira "Título" (hashtags ficam)
    return texto.strip()
