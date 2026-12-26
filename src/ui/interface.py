# interface.py - toda a tela: barra lateral (padrão dos playgrounds), formulário e resultado.

import html  # protege o texto da IA dentro do HTML
import subprocess  # para ler a versão do git
from pathlib import Path

import openai  # só para reconhecer os erros da API
import streamlit as st
from pydantic import ValidationError

from models.request_model import ContentRequest
from prompts.content_prompt import montar_pedido
from services.llm_service import gerar_texto
from ui.textos import (DATA_VERIFICACAO, IDIOMAS, OBJETIVOS, PLATAFORMAS, PROVEDORES, PUBLICOS,
                       TAMANHOS, TEXTOS, TONS)

RAIZ = Path(__file__).resolve().parent.parent.parent  # pasta principal do projeto
PASTA_CSS = Path(__file__).parent / "css"


def versao_do_codigo():
    """Mostra qual versão está rodando (ajuda a saber se o Streamlit atualizou)."""
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ,
                              capture_output=True, text=True, timeout=3).stdout.strip()
    except Exception:
        return ""


def barra_lateral():
    """Idioma, empresa de IA, modelo e chave. Devolve (idioma, frases, empresa, config da IA)."""
    with st.sidebar:
        idioma = IDIOMAS[st.selectbox("🌐", list(IDIOMAS), key="idioma")]
        t = TEXTOS[idioma]  # as frases no idioma escolhido

        st.header(t["sb_titulo"])
        # o seletor mostra o rótulo traduzido; "empresa" guarda o nome interno (Groq, OpenAI...)
        empresa = st.selectbox(t["empresa"], list(PROVEDORES), key="empresa",
                               format_func=lambda nome: PROVEDORES[nome]["rotulo"][idioma])
        provedor = PROVEDORES[empresa]
        modelo = st.text_input(t["modelo"], value=provedor["modelo"], key=f"modelo_{empresa}").strip()
        st.caption(t["aviso_modelo"].format(data=DATA_VERIFICACAO[idioma]))
        # um campo para cada empresa: a chave de uma nunca é enviada para outra
        chave = st.text_input(t["sua_chave"].format(empresa=empresa), type="password",
                              key=f"chave_{empresa}").strip()
        # o passo a passo muda conforme a empresa; começa fechado
        with st.expander(t["como_chave"].format(empresa=empresa), expanded=False):
            st.caption(provedor["custo"][idioma])
            passos = provedor["passos"][idioma] + [t["passo_final"]]
            st.markdown("\n".join(f"{i}. {passo}" for i, passo in enumerate(passos, start=1)))
        st.divider()
        st.caption(t["privacidade"].format(empresa=empresa))
        if st.button(t["limpar"], width="stretch"):
            st.session_state.texto, st.session_state.aviso = "", None
        versao = versao_do_codigo()
        if versao:
            st.caption(f"{t['versao']} {versao}")
    return idioma, t, empresa, {"chave": chave, "base_url": provedor["base_url"], "modelo": modelo}


def formulario(t, config):
    """Desenha os campos. Devolve um dicionário com as escolhas e se o botão foi clicado."""
    def nome(codigo):  # código interno -> nome no idioma da tela
        return t["op"][codigo]

    dados = {"tema": st.text_input(t["tema"], placeholder=t["tema_ex"], max_chars=300, key="tema")}
    c1, c2 = st.columns(2)
    dados["plataforma"] = c1.selectbox(t["plataforma"], PLATAFORMAS, format_func=nome, key="plataforma")
    dados["objetivo"] = c2.selectbox(t["objetivo"], OBJETIVOS, format_func=nome, key="objetivo")
    dados["tom"] = c1.selectbox(t["tom"], TONS, format_func=nome, key="tom")
    dados["publico"] = c2.selectbox(t["publico"], PUBLICOS, format_func=nome, key="publico")
    dados["tamanho"] = st.radio(t["tamanho"], TAMANHOS, format_func=nome, key="tamanho", index=1)
    dados["palavras"] = st.text_input(t["palavras"], placeholder=t["palavras_ex"], max_chars=300, key="palavras")
    st.markdown(f"**{t['incluir']}**")
    c1, c2, c3 = st.columns(3)
    dados["cta"] = c1.checkbox(t["cta"], value=True, key="cta")
    dados["hashtags"] = c2.checkbox(t["hashtags"], key="hashtags")
    dados["emojis"] = c3.checkbox(t["emojis"], value=True, key="emojis")
    # sem chave, o botão fica travado
    clicou = st.button(t["gerar"], type="primary", width="stretch", disabled=not config["chave"])
    return dados, clicou


def gerar(dados, idioma, t, config):
    """Pede o texto para a IA e guarda o resultado (ou o aviso) em st.session_state."""
    st.session_state.aviso = None
    try:
        pedido = montar_pedido(ContentRequest(idioma=idioma, **dados))
        with st.spinner(t["gerando"]):
            texto = gerar_texto(pedido, config)
        if texto:
            st.session_state.texto = texto
        else:
            st.session_state.aviso = ("warning", "resposta_vazia")
    except ValidationError:
        st.session_state.aviso = ("warning", "tema_curto")
    except openai.RateLimitError:
        st.session_state.aviso = ("warning", "limite")
    except openai.AuthenticationError:
        st.session_state.aviso = ("error", "chave_invalida")
    except openai.APIError as erro:
        # 413 = pedido grande demais para o limite por minuto da chave
        grande = getattr(erro, "status_code", None) == 413
        st.session_state.aviso = ("error", "pedido_grande" if grande else "erro_api")


def mostrar_pagina():
    st.set_page_config(page_title="AI Content Generator", page_icon="✍️", layout="wide")
    css = "".join((PASTA_CSS / nome).read_text(encoding="utf-8") for nome in ("estilo.css", "bandeiras.css"))
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    # guardados entre um clique e outro; trocar o idioma não apaga o texto
    st.session_state.setdefault("texto", "")
    st.session_state.setdefault("aviso", None)

    idioma, t, empresa, config = barra_lateral()
    st.markdown(f'<div class="hero"><h1>{t["titulo"]}</h1><p>{t["subtitulo"]}</p></div>',
                unsafe_allow_html=True)

    esquerda, direita = st.columns(2, gap="large")
    with esquerda:
        if not config["chave"]:
            st.info(t["sem_chave"].format(empresa=empresa))
        dados, clicou = formulario(t, config)
        if clicou:
            gerar(dados, idioma, t, config)
        if st.session_state.aviso:
            tipo, frase = st.session_state.aviso
            getattr(st, tipo)(t[frase].format(empresa=empresa))

    with direita:
        st.markdown(f"**{t['resultado']}**")
        texto = st.session_state.texto
        if not texto:
            st.markdown(f'<div class="texto texto--vazio">{t["vazio"]}</div>', unsafe_allow_html=True)
            return
        # html.escape: "<" vira "&lt;" (ninguém injeta código); "$" não vira fórmula
        seguro = html.escape(texto).replace("$", "&#36;").replace("\n", "<br>")
        st.markdown(f'<div class="texto">{seguro}</div>', unsafe_allow_html=True)
        st.caption(t["revise"])
        st.download_button(t["baixar"], texto.encode("utf-8-sig"), "texto.txt", "text/plain", width="stretch")
        with st.expander(t["copiar"]):
            st.code(texto, language=None, wrap_lines=True)  # tem o botão de copiar no canto
