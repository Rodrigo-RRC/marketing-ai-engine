# app.py - Gerador de Conteúdo com IA (Marketing AI Engine).
# Rodar da raiz do projeto: streamlit run src/app.py
# Este arquivo só liga as partes: a tela fica em ui/, o pedido em prompts/ e a IA em services/.

import sys  # diz ao Python onde procurar as pastas do projeto
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))

from ui.interface import mostrar_pagina  # noqa: E402

mostrar_pagina()
