#!/usr/bin/env python3
"""Converte texto em path SVG a partir das fontes vendorizadas.

Existe porque o lockup anterior era `<text>` vivo com posições cravadas
(`x="70"`, `x="182"`) calibradas para a métrica da Inter: em máquina sem a fonte
instalada, as palavras deslocavam. Logo oficial não pode depender do que está
instalado na máquina de quem abre o arquivo.

Uso:
    python3 outline-texto.py "BASALT" --fonte inter --peso 800 --tamanho 22 --tracking 0.12
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

AQUI = Path(__file__).resolve().parent
FONTES = {
    "inter": AQUI / "references" / "tipografia" / "Inter-variavel.woff2",
    "plex": AQUI / "references" / "tipografia" / "IBMPlexMono-Medium.woff2",
}


def _carregar(fonte: str, peso: int) -> TTFont:
    f = TTFont(FONTES[fonte])
    if "fvar" in f:
        return instantiateVariableFont(f, {"wght": peso}, inplace=False)
    # Fonte estática: o peso não é ajustável. Pedir um peso que ela não tem
    # devolveria o outline errado em silêncio — falha alto em vez disso.
    real = f["OS/2"].usWeightClass
    if peso != real:
        raise SystemExit(
            f"a fonte '{fonte}' é estática em peso {real}; peso {peso} foi pedido. "
            f"Use {real}, ou vendorize o arquivo do peso desejado.")
    return f


def texto_para_path(texto: str, fonte: str, peso: int,
                    tamanho_px: float, tracking_em: float) -> tuple[str, float]:
    """Devolve (d, largura_px). Linha de base em y=0, y cresce para baixo."""
    if not texto:
        # A largura de nada é zero, não negativa. Sem esta guarda, o `-
        # tracking_u` do fim (que desconta o tracking do último caractere,
        # certo para N≥1) sobra sozinho para N=0 e devolve um negativo.
        return "", 0.0
    f = _carregar(fonte, peso)
    upem = f["head"].unitsPerEm
    escala = tamanho_px / upem
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    tracking_u = tracking_em * upem

    partes: list[str] = []
    caneta_x = 0.0
    for ch in texto:
        nome = cmap.get(ord(ch))
        if nome is None:
            # ValueError, não SystemExit: esta função é biblioteca (o
            # `montar-lockup.py` importa e chama `texto_para_path`
            # diretamente) e SystemExit herda de BaseException — quem
            # capturar com `except Exception` não pegaria. A camada de CLI,
            # em `main()`, converte de volta para SystemExit.
            raise ValueError(f"glifo ausente na fonte '{fonte}': {ch!r}")
        pen = SVGPathPen(gs)
        # y negativo: a fonte cresce para cima, o SVG cresce para baixo.
        gs[nome].draw(TransformPen(pen, (escala, 0, 0, -escala, caneta_x * escala, 0)))
        d = pen.getCommands()
        if d:
            partes.append(d)
        caneta_x += gs[nome].width + tracking_u

    largura = (caneta_x - tracking_u) * escala
    return " ".join(partes), largura


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("texto")
    ap.add_argument("--fonte", choices=sorted(FONTES), required=True)
    ap.add_argument("--peso", type=int, default=400)
    ap.add_argument("--tamanho", type=float, required=True)
    ap.add_argument("--tracking", type=float, default=0.0)
    a = ap.parse_args()
    try:
        d, largura = texto_para_path(a.texto, a.fonte, a.peso, a.tamanho, a.tracking)
    except ValueError as e:
        # Mesma mensagem de sempre para quem roda no terminal; só a camada
        # de biblioteca (texto_para_path) mudou para uma exceção comum.
        raise SystemExit(str(e))
    print(d)
    print(f"{largura:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
