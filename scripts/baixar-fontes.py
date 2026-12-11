#!/usr/bin/env python3
"""Baixa Inter e IBM Plex Mono para `public/fontes/` e gera o CSS local.

A landing page carregava as duas famílias direto de `fonts.googleapis.com` e
`fonts.gstatic.com`. Isso expunha o endereço IP de todo visitante ao Google
antes de qualquer aviso de privacidade ou consentimento — uma transferência
internacional de dado pessoal que nenhum documento do projeto cobria.

Ambas as famílias são licenciadas sob a SIL Open Font License 1.1, que permite
redistribuição e hospedagem própria. Este script torna a troca reproduzível:
rode de novo quando quiser atualizar as fontes.

    python3 Front/landing-page/frontend/scripts/baixar-fontes.py

Só stdlib.
"""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "public" / "fontes"
CSS_LOCAL = RAIZ / "src" / "styles" / "fontes.css"

CSS_GOOGLE = (
    "https://fonts.googleapis.com/css2"
    "?family=IBM+Plex+Mono:ital,wght@0,400;0,500;0,600;0,700;1,400"
    "&family=Inter:wght@300;400;500;600;700;800;900"
    "&display=swap"
)

# UA moderno faz o Google servir woff2 (menor e suportado por todo navegador
# atual). Com UA antigo ele serveria ttf, dobrando o peso da página.
UA_WOFF2 = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")

CABECALHO_CSS = """/* Fontes auto-hospedadas — NÃO edite à mão.
 *
 * Gerado por `scripts/baixar-fontes.py`. Os arquivos vivem em
 * `public/fontes/` e são servidos pelo mesmo domínio da página, para que
 * nenhum visitante tenha o IP entregue a terceiro antes de consentir.
 *
 * Inter e IBM Plex Mono: SIL Open Font License 1.1.
 */

"""


def baixar(url: str, ua: str = UA_WOFF2) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main() -> int:
    DESTINO.mkdir(parents=True, exist_ok=True)

    print(f"buscando CSS em fonts.googleapis.com …")
    css = baixar(CSS_GOOGLE).decode("utf-8")

    urls = sorted(set(re.findall(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", css)))
    if not urls:
        print("erro: nenhuma URL de fonte encontrada no CSS retornado.", file=sys.stderr)
        return 1

    mapa: dict[str, str] = {}
    for i, url in enumerate(urls, 1):
        # O nome do Google é opaco; deriva um estável a partir do caminho.
        partes = url.rstrip("/").split("/")
        familia, arquivo = partes[-3], partes[-1]
        nome = f"{familia}-{arquivo}"
        alvo = DESTINO / nome
        if not alvo.exists():
            alvo.write_bytes(baixar(url))
        mapa[url] = f"/fontes/{nome}"
        print(f"  [{i:2d}/{len(urls)}] {nome}  ({alvo.stat().st_size:,} bytes)")

    for original, local in mapa.items():
        css = css.replace(original, local)

    CSS_LOCAL.write_text(CABECALHO_CSS + css, encoding="utf-8")
    total = sum(f.stat().st_size for f in DESTINO.iterdir() if f.is_file())
    print(f"\n{len(urls)} arquivo(s), {total / 1024:.0f} KB em {DESTINO}")
    print(f"CSS local: {CSS_LOCAL}")
    print("\nLembre de importar `styles/fontes.css` e remover os <link> para "
          "fonts.googleapis.com do index.html.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
