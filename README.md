# Gerador de Conteúdo com IA (Marketing AI Engine)

Página em Streamlit que escreve textos de marketing: posts, artigos e e-mails.
O visitante escolhe tema, plataforma, objetivo, tom, público e tamanho, e usa a **própria chave** de IA.

- 3 idiomas: português, inglês e espanhol (a página e o texto gerado).
- 4 empresas de IA: Groq, OpenAI, Google Gemini e Anthropic Claude.
- Resultado para copiar ou baixar em .txt.

## Rodar no computador

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run src/app.py
```

Não usa `.env`: a chave é digitada na barra lateral e fica só na sessão.

## Pastas

| Arquivo | O que faz |
|---|---|
| `src/app.py` | Liga as partes (arquivo principal no Streamlit Cloud) |
| `src/ui/interface.py` | A tela: barra lateral, formulário e resultado |
| `src/ui/textos.py` | Todas as frases nos 3 idiomas, empresas de IA, modelos e `DATA_VERIFICACAO` |
| `src/ui/css/` | Visual e fonte das bandeiras |
| `src/prompts/content_prompt.py` | Monta o pedido para a IA |
| `src/services/llm_service.py` | Regras de escrita e conversa com a IA |
| `src/models/request_model.py` | Confere os campos antes de chamar a IA |

## Limites

- O texto precisa de revisão: a IA pode errar nomes, dados e preços.
- Na Groq, o plano grátis tem limite por minuto e por dia.
- Os modelos mudam. Confira os nomes em `src/ui/textos.py` antes de publicar.
