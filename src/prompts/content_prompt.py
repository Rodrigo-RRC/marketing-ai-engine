# content_prompt.py - transforma as escolhas da tela no pedido que vai para a IA.

IDIOMAS = {"pt": "português do Brasil", "en": "inglês", "es": "espanhol da Espanha"}
PLATAFORMAS = {
    "instagram": "legenda de Instagram: primeira linha que prende a atenção e parágrafos curtos",
    "facebook": "post de Facebook: tom de conversa e parágrafos curtos",
    "linkedin": "post de LinkedIn: profissional e direto",
    "blog": "artigo de blog: título, subtítulos e parágrafos desenvolvidos",
    "email": "e-mail para clientes: comece com a linha 'Assunto:' (no idioma do texto), depois a mensagem",
}
TONS = {"informativo": "informativo, claro e objetivo", "inspirador": "inspirador e envolvente",
        "formal": "formal e profissional"}
PUBLICOS = {"geral": "público geral", "profissionais": "profissionais da área", "empresas": "empresas",
            "mulheres": "mulheres", "homens": "homens"}
TAMANHOS = {"curto": "até 100 palavras", "medio": "até 250 palavras", "longo": "até 500 palavras"}
EMOJIS = {"curto": "3 a 4", "medio": "5 a 7", "longo": "7 a 10"}  # quantos, conforme o tamanho
OBJETIVOS = {
    "conversao": "vender: mostre o benefício e leve ao próximo passo",
    "engajamento": "gerar comentários: traga uma pergunta que dê vontade de responder",
    "educacao": "ensinar: explique o assunto de um jeito que o cliente use no dia a dia",
    "autoridade": "mostrar conhecimento: traga uma explicação que só quem entende daria",
}


def montar_pedido(d):
    linhas = [
        f"Escreva em {IDIOMAS[d.idioma]}.",
        f"Tema: {d.tema}",
        f"Formato: {PLATAFORMAS[d.plataforma]}",
        f"Tom: {TONS[d.tom]}",
        f"Público: {PUBLICOS[d.publico]}",
        f"Tamanho: {TAMANHOS[d.tamanho]}",
        f"Objetivo: {OBJETIVOS[d.objetivo]}",
    ]
    if d.palavras.strip():
        linhas.append(f"Use estas palavras-chave de forma natural: {d.palavras}")
    linhas.append("Termine com uma chamada para ação clara." if d.cta else "Não coloque chamada para ação.")
    linhas.append("No fim, coloque de 5 a 8 hashtags ligadas ao tema." if d.hashtags else "Não use hashtags.")
    if d.emojis:
        linhas.append(f"OBRIGATÓRIO: use de {EMOJIS[d.tamanho]} emojis coloridos ligados ao tema, espalhados pelo "
                      "texto: um na primeira linha e os outros no começo ou no fim dos parágrafos.")
    else:
        linhas.append("Não use emojis.")
    return "\n".join(linhas)
