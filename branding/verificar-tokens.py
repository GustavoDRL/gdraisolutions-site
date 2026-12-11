#!/usr/bin/env python3
"""Verifica que os tokens canônicos cumprem o que os comentários prometem.

`tokens.css` anota a razão de contraste ao lado de vários pares. Anotação que
ninguém confere é alegação, não garantia — e a paleta inteira existe porque a
anterior alegava acessibilidade que não entregava (o botão primário reprovava
em 3.71:1 nas 882 ocorrências espalhadas pelo produto).

Este script lê o CSS, resolve as cadeias de `var(--…)` até chegar num hex, e
mede cada par de fato, nos dois temas.

A matriz cruzada (todo texto sobre toda superfície) também prova alguns pares
ilegais por natureza — não porque um token esteja errado, mas porque aquele
token nunca deveria pousar naquele fundo. Esses pares vivem em PROIBIDOS, não
em PARES, e o script checa os dois sentidos: todo par de PARES tem de passar;
todo par de PROIBIDOS tem de reprovar. Se um proibido passar, é o contrato
mudando (alguém tocou num token) — o script sai 1 e sugere promovê-lo.

Uso:
    python3 verificar-tokens.py            # sai 1 se qualquer par reprovar
    python3 verificar-tokens.py --lista    # imprime todos os tokens resolvidos
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CSS = Path(__file__).resolve().parent / "tokens.css"

PISO_AA = 4.5          # texto normal
PISO_AA_GRANDE = 3.0   # texto grande e componente de interface

# Superfícies do sistema — todo texto e todo `--brand-on-bg` pode pousar em
# qualquer uma delas, então o par tem de ser medido contra cada uma. Foi a
# ausência disso que deixou --text-tertiary passar sobre --bg-canvas
# (4,75:1) e reprovar, sem que nenhum verificador acusasse, sobre
# --bg-surface (4,19:1) e --bg-elevated (3,68:1).
SUPERFICIES = [
    ("--bg-canvas",   "canvas"),
    ("--bg-surface",  "superfície"),
    ("--bg-elevated", "elevada"),
    ("--bg-field",    "campo"),
    ("--bg-sunken",   "sunken"),
]

TEXTOS = [
    ("--text-primary",   "texto principal"),
    ("--text-secondary", "texto secundário"),
    ("--text-tertiary",  "texto terciário"),
]

# (rótulo, token de frente, token de fundo, piso)
PARES = [
    ("botão primário",             "--brand-fill-ink",         "--brand-fill",  PISO_AA),
    ("foco",                       "--brand-focus",            "--bg-canvas",   PISO_AA_GRANDE),
    ("o precioso",                 "--precious",               "--bg-canvas",   PISO_AA),
    ("confirmação",                "--state-ok",               "--bg-canvas",   PISO_AA),
    ("aviso",                      "--state-warn",             "--state-warn-bg",   PISO_AA),
    ("perigo",                     "--state-danger",           "--bg-canvas",   PISO_AA),
    ("perigo no fundo de perigo",  "--state-danger",           "--state-danger-bg", PISO_AA),
    ("ação destrutiva",            "--state-danger-fill-ink",  "--state-danger-fill", PISO_AA),
    ("série de dados 1",           "--data-1",                 "--bg-canvas",   PISO_AA),
    ("série de dados 2",           "--data-2",                 "--bg-canvas",   PISO_AA),
    ("série de dados 3",           "--data-3",                 "--bg-canvas",   PISO_AA),
    ("série de dados 4",           "--data-4",                 "--bg-canvas",   PISO_AA),
    ("série de dados 5",           "--data-5",                 "--bg-canvas",   PISO_AA),
]

# Pares que a própria matriz cruzada prova ilegais. Não pertencem a PARES —
# ali "reprovar" seria uma regressão; aqui, reprovar É o comportamento
# esperado. Ficam declarados em vez de simplesmente ausentes porque um par
# ausente é indistinguível de um par nunca cogitado: a próxima pessoa que
# mexer nos tokens não tem como saber que este já foi medido e reprovado de
# propósito. Cada linha existe por um número medido nesta mesma matriz —
# ver PALETA.md, tabela "Onde cada token de texto pode viver".
#
# (rótulo, token de frente, token de fundo, tema em que reprova, piso, substituto)
PROIBIDOS = [
    ("texto terciário sobre superfície", "--text-tertiary",  "--bg-surface",  "ESCURO", PISO_AA, "--text-secondary"),
    ("texto terciário sobre elevada",    "--text-tertiary",  "--bg-elevated", "ESCURO", PISO_AA, "--text-secondary"),
    ("texto secundário sobre sunken",    "--text-secondary", "--bg-sunken",   "CLARO",  PISO_AA, "--text-primary"),
    ("texto terciário sobre sunken",     "--text-tertiary",  "--bg-sunken",   "CLARO",  PISO_AA, "--text-primary"),
]
_TOKENS_PROIBIDOS = {(frente, fundo) for _, frente, fundo, _, _, _ in PROIBIDOS}

for _texto_tok, _texto_nome in TEXTOS:
    for _bg_tok, _bg_nome in SUPERFICIES:
        if (_texto_tok, _bg_tok) in _TOKENS_PROIBIDOS:
            continue
        PARES.append((f"{_texto_nome} sobre {_bg_nome}", _texto_tok, _bg_tok, PISO_AA))

for _bg_tok, _bg_nome in SUPERFICIES:
    PARES.append((f"marca sobre {_bg_nome}", "--brand-on-bg", _bg_tok, PISO_AA))

# Pares em que as duas cores precisam ser DISTINGUÍVEIS entre si, não legíveis
# uma sobre a outra. Uma borda que some achata a tela; dois níveis de
# superfície iguais deixam de ser dois níveis.
DISTINTOS = [
    # Um painel sem borda precisa se ler como painel só pelo fundo.
    ("canvas × superfície",   "--bg-canvas",  "--bg-surface",  1.10),
    ("superfície × elevada",  "--bg-surface", "--bg-elevated", 1.08),
    # O campo de entrada SEMPRE carrega `--border-strong` neste sistema, então
    # o fundo dele é reforço, não o que delimita. Piso mais baixo de propósito.
    ("canvas × campo",        "--bg-canvas",  "--bg-field",    1.03),
    ("borda × superfície",    "--border-default", "--bg-surface", 1.10),
    ("borda forte × borda",   "--border-strong",  "--border-default", 1.15),
]


def blocos(css: str) -> dict[str, dict[str, str]]:
    """Separa as declarações por tema: 'raiz', 'escuro' e 'claro'.

    Os comentários saem antes de qualquer coisa: o cabeçalho deste CSS é longo
    e, sem removê-lo, ele entra no grupo do seletor e faz `== ":root"` falhar —
    o bloco de primitivas some e todos os `var()` deixam de resolver.
    """
    css = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)
    out = {"raiz": {}, "escuro": {}, "claro": {}}
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        seletor, corpo = m.group(1).strip(), m.group(2)
        if "[data-theme=\"light\"]" in seletor:
            alvo = "claro"
        elif "[data-theme=\"dark\"]" in seletor or seletor.strip() == ":root":
            alvo = "escuro" if "dark" in seletor else "raiz"
        else:
            continue
        for d in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", corpo):
            out[alvo][d.group(1)] = d.group(2).strip()
    return out


def resolver(token: str, mapa: dict[str, str], base: dict[str, str], vistos=None) -> str | None:
    """Segue a cadeia de var() até um hex. Devolve None se acabar em rgba()."""
    vistos = vistos or set()
    if token in vistos:
        return None
    vistos.add(token)
    valor = mapa.get(token, base.get(token))
    if valor is None:
        return None
    valor = valor.strip()
    if valor.startswith("#"):
        h = valor.lstrip("#")
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return "#" + h.upper() if len(h) == 6 else None
    m = re.match(r"var\(\s*(--[\w-]+)\s*\)", valor)
    if m:
        return resolver(m.group(1), mapa, base, vistos)
    return None


def canal(v: float) -> float:
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def lum(h: str) -> float:
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def razao(a: str, b: str) -> float:
    x, y = lum(a), lum(b)
    hi, lo = max(x, y), min(x, y)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lista", action="store_true", help="imprime os tokens resolvidos")
    args = ap.parse_args()

    css = CSS.read_text(encoding="utf-8")
    b = blocos(css)
    base = b["raiz"]
    temas = {"ESCURO": {**base, **b["escuro"]}, "CLARO": {**base, **b["claro"]}}

    falhas, pulados = 0, []

    for nome, mapa in temas.items():
        print(f"\n── TEMA {nome} " + "─" * (58 - len(nome)))

        if args.lista:
            for t in sorted(k for k in mapa if k.startswith(("--bg", "--text", "--brand",
                                                            "--state", "--precious",
                                                            "--border", "--data"))):
                print(f"    {t:26} {resolver(t, mapa, base) or mapa[t]}")
            print()

        print("  legibilidade (frente sobre fundo)")
        for rot, frente, fundo, piso in PARES:
            a, c = resolver(frente, mapa, base), resolver(fundo, mapa, base)
            if not a or not c:
                pulados.append(f"{nome} · {rot} (valor não-hex, ex. rgba)")
                continue
            v = razao(a, c)
            ok = v >= piso
            falhas += 0 if ok else 1
            marca = "✓" if ok else "✕"
            print(f"    {marca} {rot:32} {v:6.2f}:1   piso {piso}")

        print("  separação (uma cor tem de se distinguir da outra)")
        for rot, x, y, piso in DISTINTOS:
            a, c = resolver(x, mapa, base), resolver(y, mapa, base)
            if not a or not c:
                pulados.append(f"{nome} · {rot}")
                continue
            v = razao(a, c)
            ok = v >= piso
            falhas += 0 if ok else 1
            marca = "✓" if ok else "✕"
            print(f"    {marca} {rot:32} {v:6.2f}:1   piso {piso}")

    print("\n── PARES PROIBIDOS (cada um TEM de reprovar)")
    promovivel = 0
    for rot, frente, fundo, tema, piso, substituto in PROIBIDOS:
        mapa = temas[tema]
        a, c = resolver(frente, mapa, base), resolver(fundo, mapa, base)
        if not a or not c:
            pulados.append(f"{tema} · {rot} (proibido, valor não-hex)")
            continue
        v = razao(a, c)
        reprovou_de_fato = v < piso
        marca = "✓" if reprovou_de_fato else "✕"
        motivo = (f"usar {substituto} no lugar" if reprovou_de_fato
                  else f"PASSOU — considere promover para PARES (piso {piso})")
        print(f"    {marca} {rot:32} {v:6.2f}:1   piso {piso}   ({tema.lower()})   {motivo}")
        promovivel += 0 if reprovou_de_fato else 1

    if pulados:
        print("\n── NÃO MEDIDOS (valor com transparência; dependem do que está atrás)")
        for p in pulados:
            print(f"    · {p}")

    print()
    if falhas and promovivel:
        print(f"REPROVOU em {falhas} par(es); e {promovivel} par(es) proibido(s) passaram indevidamente.")
        return 1
    if falhas:
        print(f"REPROVOU em {falhas} par(es).")
        return 1
    if promovivel:
        print(f"{promovivel} par(es) proibido(s) passaram indevidamente — "
              "o contrato mudou, avalie promovê-los para PARES.")
        return 1
    print("TODOS OS PARES PASSAM, E TODOS OS PROIBIDOS REPROVAM, COMO DEVEM.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
