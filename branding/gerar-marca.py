#!/usr/bin/env python3
"""Emite as variantes concretas da marca a partir das fontes parametrizadas.

A causa do defeito de 2026-09-06 não foi a cor errada: foi a marca carregar hex
cravado, sem nada ligando esses valores a `tokens.css`. Aqui a fonte carrega
`var(--token, #fallback)` e este script resolve o token contra o tema pedido —
mesma arquitetura de `migracao/parametrizar-telas.py` para as 68 telas.

Uso:
    python3 gerar-marca.py            # emite tudo
    python3 gerar-marca.py --simular  # diz o que faria
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MARCA = AQUI / "assets" / "marca"
FONTE = MARCA / "fonte"
PNG = MARCA / "png"

VAR = re.compile(r"var\(\s*(--[a-z0-9-]+)\s*(?:,\s*([^)]+))?\)")
FORMA = re.compile(r"<(?:path|polygon)\b[^>]*/>")
INICIO_FORMA = re.compile(r"<(?:path|polygon)\b")
TAMANHOS_PNG = (512, 256, 128, 64, 32, 16)
TAMANHOS_ICO = (16, 32, 48)


def utilitarios():
    spec = importlib.util.spec_from_file_location("vtok", AQUI / "verificar-tokens.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def resolver_tema(svg: str, tema: str, vtok, mapas) -> str:
    """Troca cada var(--token, #fallback) pelo hex do token naquele tema."""
    def troca(m: re.Match) -> str:
        token, fallback = m.group(1), (m.group(2) or "").strip()
        valor = vtok.resolver(token, mapas[tema], mapas["raiz"])
        if valor is None:
            # O fallback existe para o SVG-fonte renderizar sozinho no navegador,
            # sem contexto de CSS. No arquivo EMITIDO ele seria hex que não
            # rastreia mais tokens.css — exatamente a divergência silenciosa que
            # este gerador existe para impedir. Falha alto.
            raise SystemExit(
                f"token {token} não resolve no tema {tema}"
                + (f" (o fallback {fallback} não vale como saída de produção)" if fallback else ""))
        return valor
    return VAR.sub(troca, svg)


def resolver_mono(svg: str) -> str:
    """Reduz o arquivo a currentColor pelos papéis declarados em data-mono.

    Na variante de uma cor a marca se reduz a quatro papéis:
      traco  — contorno em currentColor, preenchimento vazado
      tinta  — preenchida em currentColor (é o que o wordmark usa; contornada
               a 22px a letra fica ilegível)
      massa  — vazada, some do desenho de uma cor
      vazio  — removida por completo (a fenda vira recorte)

    É o teste mais duro do desenho: se a marca não se sustenta assim, a
    geometria está errada, não a paleta.
    """
    # A regex só enxerga forma auto-fechada e sem `>` dentro de valor de
    # atributo. Uma forma que ela não casa sairia do mono com o var() literal,
    # em silêncio. Conta antes e compara.
    inicios = list(INICIO_FORMA.finditer(svg))
    casadas_inicio = {m.start() for m in FORMA.finditer(svg)}
    if len(inicios) != len(casadas_inicio):
        # Quem casou não diz quem escapou — aponta a(s) forma(s) que a regex
        # não reconheceu, com linha e um trecho, para quem está iterando o
        # desenho não precisar caçar na mão.
        escapadas = [m for m in inicios if m.start() not in casadas_inicio]
        apontamentos = "\n".join(
            f"      linha {svg.count(chr(10), 0, m.start()) + 1}: "
            f"{svg[m.start():m.start() + 80]!r}"
            for m in escapadas
        )
        raise SystemExit(
            f"{len(inicios)} formas declaradas e {len(casadas_inicio)} reconhecidas: alguma não é "
            f"auto-fechada, ou tem '>' dentro de valor de atributo. As duas coisas "
            f"são proibidas pela convenção da marca.\n{apontamentos}")

    def por_forma(m: re.Match) -> str:
        forma = m.group(0)
        achado = re.search(r'data-mono="([a-z]+)"', forma)
        papel = achado.group(1) if achado else "massa"
        if papel == "vazio":
            return ""
        forma = re.sub(r'\sfill="[^"]*"', "", forma)
        forma = re.sub(r'\sstroke="[^"]*"', "", forma)
        if papel == "tinta":
            atributos = 'fill="currentColor"'
        elif papel == "traco":
            atributos = 'fill="none" stroke="currentColor"'
        else:                                    # massa: vazada, não desenha
            atributos = 'fill="none"'
        return re.sub(r"<(path|polygon)\b", rf"<\1 {atributos}", forma, count=1)
    return FORMA.sub(por_forma, svg)


def emitir(origem: Path, vtok, mapas, simular: bool) -> None:
    """Resolve os três temas ANTES de escrever qualquer um deles.

    Escrever à medida que resolve deixava saída parcial no disco quando o
    terceiro tema abortava: o arquivo-fonte era rejeitado, mas duas variantes
    dele ficavam lá, plausíveis e velhas. Numa task de desenho, que roda o
    gerador dezenas de vezes iterando, variante velha é armadilha.
    """
    base = origem.stem
    bruto = origem.read_text(encoding="utf-8")
    resolvidos = {
        tema: (resolver_mono(bruto) if tema == "mono"
               else resolver_tema(bruto, tema, vtok, mapas))
        for tema in ("escuro", "claro", "mono")
    }
    for tema, conteudo in resolvidos.items():
        saida = MARCA / f"{base}-{tema}.svg"
        if simular:
            print(f"  · escreveria {saida.name}")
        else:
            saida.write_text(conteudo, encoding="utf-8")
            print(f"  ✓ {saida.name}")


def rasterizar(simular: bool) -> None:
    """Favicon, ícones de plataforma e a escada de PNG."""
    reduzido = MARCA / "simbolo-reduzido-escuro.svg"
    pleno = MARCA / "simbolo-pleno-escuro.svg"
    if simular:
        print("  · rasterizaria favicon.svg, favicon.ico, apple-touch-icon.png, "
              "maskable-512.png e png/")
        return

    (MARCA / "favicon.svg").write_text(reduzido.read_text(encoding="utf-8"), encoding="utf-8")
    PNG.mkdir(parents=True, exist_ok=True)

    for px in TAMANHOS_PNG:
        origem = reduzido if px <= 32 else pleno
        subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px),
                        str(origem), "-o", str(PNG / f"marca-{px}.png")], check=True)

    # O .ico pede 48, que não está na escada de png/ declarada no manifesto.
    # Renderiza o que faltar em arquivo temporário em vez de sujar png/ com um
    # tamanho que ninguém declarou.
    fontes_ico, temporarios = [], []
    for px in TAMANHOS_ICO:
        pronto = PNG / f"marca-{px}.png"
        if pronto.exists():
            fontes_ico.append(str(pronto))
            continue
        avulso = MARCA / f".ico-{px}.png"
        subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px),
                        str(reduzido if px <= 32 else pleno), "-o", str(avulso)], check=True)
        fontes_ico.append(str(avulso))
        temporarios.append(avulso)
    try:
        subprocess.run(["magick", *fontes_ico, str(MARCA / "favicon.ico")], check=True)
    finally:
        for avulso in temporarios:
            avulso.unlink(missing_ok=True)

    # apple-touch: fundo opaco e ~12% de respiro; iOS não respeita transparência
    intermediario = MARCA / "apple-touch-base.png"
    try:
        subprocess.run(["rsvg-convert", "-w", "142", "-h", "142", str(pleno),
                        "-o", str(intermediario)], check=True)
        subprocess.run(["magick", str(intermediario), "-background", "#0B0F12",
                        "-gravity", "center", "-extent", "180x180",
                        str(MARCA / "apple-touch-icon.png")], check=True)
    finally:
        intermediario.unlink(missing_ok=True)

    # maskable: a área segura do PWA é 80% do lado
    intermediario = MARCA / "maskable-base.png"
    try:
        subprocess.run(["rsvg-convert", "-w", "410", "-h", "410", str(pleno),
                        "-o", str(intermediario)], check=True)
        subprocess.run(["magick", str(intermediario), "-background", "#0B0F12",
                        "-gravity", "center", "-extent", "512x512",
                        str(MARCA / "maskable-512.png")], check=True)
    finally:
        intermediario.unlink(missing_ok=True)

    print("  ✓ favicon.svg · favicon.ico · apple-touch-icon.png · maskable-512.png · png/")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--simular", action="store_true")
    a = ap.parse_args()

    if not FONTE.is_dir():
        print(f"sem fontes parametrizadas em {FONTE}")
        return 1

    vtok = utilitarios()
    b = vtok.blocos((AQUI / "tokens.css").read_text(encoding="utf-8"))
    mapas = {"raiz": b["raiz"], "escuro": b["escuro"], "claro": b["claro"]}

    for origem in sorted(FONTE.glob("*.svg")):
        print(origem.name)
        emitir(origem, vtok, mapas, a.simular)
    rasterizar(a.simular)
    return 0


if __name__ == "__main__":
    sys.exit(main())
