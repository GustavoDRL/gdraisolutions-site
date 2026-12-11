#!/usr/bin/env python3
"""Impede a marca de divergir da paleta em silêncio.

Cada regra aqui existe por um defeito medido em 2026-09-06, quando a logo era o
único artefato da identidade que nenhum teste olhava: dez das onze cores fora de
`tokens.css`, o lockup sumindo no tema claro, o favicon virando borrão a 16px.

`verificar-telas.py` varre `Front/TELAS` e nunca `assets/`. Este varre `assets/marca/`.

Uso:
    python3 verificar-marca.py              # o conjunto real tem de passar
    python3 verificar-marca.py --fixtures   # cada fixture tem de REPROVAR
    python3 verificar-marca.py --contato    # gera o contato de tamanhos
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CSS = AQUI / "tokens.css"
MARCA = AQUI / "assets" / "marca"
FIXTURES = AQUI / "references" / "marca" / "fixtures" / "reprovam"
CONTATO = AQUI / "references" / "marca" / "contato-de-tamanhos.png"

PISO_GRAFICO = 3.0          # WCAG 1.4.11, contraste de elemento gráfico
TETO_NOS = {"pleno": 16, "reduzido": 10}
PREFIXO_ID = "bid-"

MANIFESTO = [
    "fonte/simbolo-pleno.svg",
    "fonte/simbolo-reduzido.svg",
    "fonte/lockup-horizontal.svg",
    "fonte/lockup-vertical.svg",
    "simbolo-pleno-escuro.svg", "simbolo-pleno-claro.svg", "simbolo-pleno-mono.svg",
    "simbolo-reduzido-escuro.svg", "simbolo-reduzido-claro.svg", "simbolo-reduzido-mono.svg",
    "lockup-horizontal-escuro.svg", "lockup-horizontal-claro.svg", "lockup-horizontal-mono.svg",
    "lockup-vertical-escuro.svg", "lockup-vertical-claro.svg", "lockup-vertical-mono.svg",
    "favicon.svg", "favicon.ico", "apple-touch-icon.png", "maskable-512.png",
]

HEX = re.compile(r"#([0-9A-Fa-f]{6})\b")
IDS = re.compile(r'\bid="([^"]+)"')
TEXTO = re.compile(r"<text\b")
NO = re.compile(r"[MLHVCSQTAZ]", re.IGNORECASE)

# Aridade (quantidade de números esperada) de cada comando de path — usada
# para detectar coordenada implícita: a convenção da marca a proíbe, mas
# nada verificava isso até aqui.
ARIDADE_COMANDO = {
    "M": 2, "L": 2, "H": 1, "V": 1,
    "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0,
}
COMANDO = re.compile(r"([MLHVCSQTAZ])([^MLHVCSQTAZ]*)", re.IGNORECASE)
NUMERO = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def utilitarios():
    """Carrega blocos/resolver/razao de verificar-tokens.py (nome com hífen)."""
    spec = importlib.util.spec_from_file_location("vtok", AQUI / "verificar-tokens.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def paths_do_simbolo_fonte() -> list[str]:
    """Todo `d=` de `fonte/simbolo-pleno.svg` — a fonte da verdade da geometria.

    Comparado contra os arquivos-FONTE dos lockups (regra 9), nunca contra os
    emitidos: nos emitidos os `var()` já viraram hex, o que faria a mesma
    string de `d=` bater por acidente mesmo se a geometria tivesse mudado só
    ali — a rota fonte-contra-fonte é a única onde comparar string basta,
    porque `montar-lockup.py` copia o `d=` do símbolo-fonte literalmente, sem
    tocar nele.
    """
    svg = (MARCA / "fonte" / "simbolo-pleno.svg").read_text(encoding="utf-8")
    return re.findall(r'\sd="([^"]+)"', svg)


def nivel_de(nome: str) -> str:
    return "reduzido" if "reduzido" in nome or nome.startswith("favicon") else "pleno"


def tema_de(nome: str) -> str:
    if "claro" in nome:
        return "claro"
    if "mono" in nome:
        return "mono"
    return "escuro"


def verificar_coordenada_implicita(d: str, caminho: Path) -> None:
    """Falha alto se algum comando do path tiver coordenada implícita.

    A restrição global do projeto já proíbe path como `M4 20 12 4 20 20Z`
    (um M seguido de mais dois pares de número, que o SVG trata como dois L
    implícitos) — mas nada verificava isso. Depois de cada letra de comando,
    conta quantos números vêm antes da próxima letra e compara com a aridade
    esperada; qualquer divergência é coordenada implícita (ou path
    malformado), e as duas coisas são proibidas pela mesma regra.
    """
    for m in COMANDO.finditer(d):
        letra = m.group(1).upper()
        aridade = ARIDADE_COMANDO[letra]
        n = len(NUMERO.findall(m.group(2)))
        if n != aridade:
            raise SystemExit(
                f"coordenada implícita em {caminho.name}: comando '{m.group(1)}' "
                f"tem {n} número(s) antes do próximo comando, a aridade esperada "
                f"é {aridade}. d=\"{d}\"")


def contar_nos(svg: str, caminho: Path) -> int:
    """Nós de comando na maior forma do arquivo."""
    maior = 0
    for d in re.findall(r'\sd="([^"]+)"', svg):
        verificar_coordenada_implicita(d, caminho)
        maior = max(maior, len(NO.findall(d)))
    for pts in re.findall(r'\spoints="([^"]+)"', svg):
        maior = max(maior, len(pts.split()))
    return maior


LOCKUPS_FONTE = {"lockup-horizontal.svg", "lockup-vertical.svg"}


def checar(caminho: Path, paleta: set[str], vtok, mapas, simbolo_ds: list[str]) -> list[str]:
    """Devolve a lista de falhas do arquivo. Lista vazia = passou."""
    falhas: list[str] = []
    if caminho.suffix != ".svg":
        return falhas
    svg = caminho.read_text(encoding="utf-8")
    nome = caminho.name
    nivel, tema = nivel_de(nome), tema_de(nome)

    # 1 — cor fora da paleta
    for h in {m.upper() for m in HEX.findall(svg)}:
        if h not in paleta:
            falhas.append(f"1 · cor #{h} não existe em tokens.css")

    # 2 — contorno com contraste insuficiente contra o fundo do tema
    if tema in ("escuro", "claro"):
        fundo = vtok.resolver("--bg-canvas", mapas[tema], mapas["raiz"])
        tracos = " ".join(re.findall(r'stroke="([^"]+)"', svg))
        for traco in {m.upper() for m in HEX.findall(tracos)}:
            v = vtok.razao("#" + traco, fundo)
            if v < PISO_GRAFICO:
                falhas.append(
                    f"2 · contorno #{traco} dá {v:.2f}:1 sobre {fundo} (piso {PISO_GRAFICO})")

    # 3 — texto vivo
    if TEXTO.search(svg):
        falhas.append("3 · contém <text> vivo; wordmark tem de ser path")

    # 4 — id sem prefixo
    for i in IDS.findall(svg):
        if not i.startswith(PREFIXO_ID):
            falhas.append(f"4 · id '{i}' sem o prefixo '{PREFIXO_ID}'")

    # 5 — orçamento de nós. Só para o símbolo: o teto existe para a silhueta, e
    # um wordmark em path tem centenas de nós por natureza.
    if not nome.startswith("lockup"):
        n = contar_nos(svg, caminho)
        if n > TETO_NOS[nivel]:
            falhas.append(f"5 · {n} nós na maior forma; teto do nível {nivel} é {TETO_NOS[nivel]}")

    # 6 — acessibilidade
    if 'role="img"' not in svg:
        falhas.append('6 · falta role="img"')
    if "<title>" not in svg:
        falhas.append("6 · falta <title>")

    # 7 — a escassez da ametista, virada teste
    if nivel == "reduzido":
        ametista = vtok.resolver("--precious", mapas["escuro"], mapas["raiz"])
        if ametista and ametista.lstrip("#").upper() in {m.upper() for m in HEX.findall(svg)}:
            falhas.append("7 · ametista em arquivo de nível reduzido; ela é escassa por regra")

    # 9 — o símbolo embutido no lockup tem de bater com o símbolo-fonte atual.
    # `montar-lockup.py` copia a geometria de `fonte/simbolo-pleno.svg` para
    # dentro do lockup; se o símbolo mudar depois e ninguém remontar, o
    # lockup carrega geometria velha em silêncio — foi exatamente o defeito
    # medido em 2026-09-06 (o alicerce e o tom do degrau mudaram duas vezes
    # e nenhum dos 10 paths atuais aparecia mais em nenhum dos dois lockups).
    # Só vale para os arquivos FONTE (nome cru, sem tema): nos emitidos os
    # `var()` já viraram hex, o que quebraria a comparação por motivo errado
    # (cor resolvida, não geometria divergente) a cada `gerar-marca.py`.
    if caminho.parent.name == "fonte" and nome in LOCKUPS_FONTE:
        faltam = [d for d in simbolo_ds if d not in svg]
        if faltam:
            falhas.append(
                f"9 · símbolo embutido desatualizado: {len(faltam)}/{len(simbolo_ds)} "
                f"path(s) de fonte/simbolo-pleno.svg ausentes de {nome} — rode "
                f"`.venv-marca/bin/python montar-lockup.py` para remontar; primeiro "
                f"que falta: d=\"{faltam[0]}\"")

    return falhas


def gerar_contato() -> None:
    """A evidência que ninguém tinha: a marca em cinco tamanhos, nos dois fundos."""
    CONTATO.parent.mkdir(parents=True, exist_ok=True)
    tiras = []
    try:
        for tema, fundo in (("escuro", "#0B0F12"), ("claro", "#F4F2EC")):
            pecas = []
            for px in (16, 24, 32, 64, 128):
                arq = MARCA / (f"simbolo-reduzido-{tema}.svg" if px <= 32
                               else f"simbolo-pleno-{tema}.svg")
                saida = CONTATO.parent / f".contato-{tema}-{px}.png"
                subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px), "-b", fundo,
                                str(arq), "-o", str(saida)], check=True)
                ampliado = CONTATO.parent / f".contato-{tema}-{px}-amp.png"
                subprocess.run(["magick", str(saida), "-filter", "point",
                                "-resize", "128x128", "-background", fundo,
                                "-gravity", "center", "-extent", "160x160", str(ampliado)], check=True)
                pecas.append(str(ampliado))
            tira = CONTATO.parent / f".contato-{tema}.png"
            subprocess.run(["magick", *pecas, "+append", str(tira)], check=True)
            tiras.append(str(tira))
        subprocess.run(["magick", *tiras, "-append", str(CONTATO)], check=True)
    finally:
        # Mesmo padrão de rasterizar() em gerar-marca.py: se uma chamada
        # falhar no meio, os arquivos temporários já gravados não ficam
        # esquecidos no disco.
        for temporario in CONTATO.parent.glob(".contato-*"):
            temporario.unlink(missing_ok=True)
    print(f"contato de tamanhos → {CONTATO}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures", action="store_true",
                    help="roda contra os fixtures; cada um TEM de reprovar")
    ap.add_argument("--contato", action="store_true", help="gera o contato de tamanhos")
    args = ap.parse_args()

    vtok = utilitarios()
    css = CSS.read_text(encoding="utf-8")
    b = vtok.blocos(css)
    mapas = {"raiz": b["raiz"], "escuro": b["escuro"], "claro": b["claro"]}
    paleta = {m.upper() for m in HEX.findall(css)}
    simbolo_ds = paths_do_simbolo_fonte()

    if args.fixtures:
        print("── FIXTURES (cada um tem de reprovar)\n")
        erros = 0
        for f in sorted(FIXTURES.glob("*.svg")):
            falhas = checar(f, paleta, vtok, mapas, simbolo_ds)
            reprovou = bool(falhas)
            motivo = falhas[0] if falhas else "PASSOU — o verificador está cego"
            print(f"  {'✓' if reprovou else '✕'} {f.name:26} {motivo}")
            erros += 0 if reprovou else 1
        print()
        print("TODOS OS FIXTURES REPROVAM, COMO DEVEM." if not erros
              else f"{erros} fixture(s) passaram indevidamente.")
        return 1 if erros else 0

    print("── CONJUNTO DA MARCA\n")
    erros = 0

    # 8 — manifesto completo
    for rel in MANIFESTO:
        if not (MARCA / rel).exists():
            print(f"  ✕ 8 · declarado no manifesto e ausente: {rel}")
            erros += 1

    for f in sorted(MARCA.rglob("*.svg")):
        falhas = checar(f, paleta, vtok, mapas, simbolo_ds)
        if falhas:
            erros += len(falhas)
            print(f"  ✕ {f.relative_to(MARCA)}")
            for x in falhas:
                print(f"      {x}")
        else:
            print(f"  ✓ {f.relative_to(MARCA)}")

    if args.contato:
        print()
        gerar_contato()

    print()
    if erros:
        print(f"REPROVOU em {erros} ponto(s).")
        return 1
    print("A MARCA PASSA EM TODAS AS REGRAS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
