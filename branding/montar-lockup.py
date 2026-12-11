#!/usr/bin/env python3
"""Monta os lockups horizontal e vertical com o wordmark convertido em path.

Existe porque o lockup antigo (`historico` / `assets/logo-horizontal.svg`) usava
`<text>` vivo com posições cravadas — `x="70"` para BASALT, `x="182"` para ID —
calibradas na métrica da Inter instalada. Em máquina sem a fonte, as palavras
deslocavam: reproduzido no render sem Inter, o vão entre BASALT e ID abria de
forma grotesca. Pior: BASALT saía `fill="#F4F2EC"` sobre o fundo claro
`#F4F2EC` que o próprio brand book recomenda — a palavra sumia por completo.

Aqui cada palavra vira path via `outline-texto.py` (fontTools, fonte
vendorizada) e a posição de cada peça é CALCULADA a partir da largura medida
da anterior, nunca cravada. `verificar-marca.py` reprova qualquer `<text>`
vivo em arquivo emitido — regra 3, o motivo desta task existir.

Rodada 2 (2026-09-06): o `viewBox` fechava exatamente na soma do conteúdo,
sem folga nenhuma — o `D` de `ID` encostava na borda direita no horizontal, e
o wordmark do vertical era mais largo que o próprio quadro. A correção monta
cada lockup em duas passadas: a primeira posiciona símbolo e texto como
antes (sem margem); a segunda mede a caixa de TINTA real da composição
inteira (não a caixa nominal do símbolo, nem a largura de avanço da fonte —
as duas têm folga própria embutida que não é o respiro do lockup) e desloca
tudo de modo que a tinta mais extrema em cada lado fique a exatamente
`respiro()` da borda. Isso garante folga simétrica nos quatro lados
independente de qual elemento (símbolo, palavra ou subtítulo) for o mais
extremo em cada direção.

Uso:
    .venv-marca/bin/python montar-lockup.py
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

AQUI = Path(__file__).resolve().parent
FONTE_DIR = AQUI / "assets" / "marca" / "fonte"
SIMBOLO_PLENO = FONTE_DIR / "simbolo-pleno.svg"

Bbox = tuple[float, float, float, float]  # (min_x, min_y, max_x, max_y)

# --- cor, por token (ver tabela da task) -----------------------------------
COR_BASALT = "var(--text-primary, #F4F2EC)"
COR_ID = "var(--brand-on-bg, #9ACBA8)"
COR_SUBTITULO = "var(--text-secondary, #8E98A4)"

# --- tipografia --------------------------------------------------------
TRACKING_WORDMARK = 0.12
TRACKING_SUBTITULO = 0.24

CORPO_WORDMARK_H = 22.0
CORPO_SUBTITULO_H = 7.5
CORPO_WORDMARK_V = 17.0
CORPO_SUBTITULO_V = 7.0

# --- composição ----------------------------------------------------------
# Espaço entre BASALT e ID: proporcional ao corpo do wordmark, não um número
# solto — muda de tamanho junto com o texto se o corpo mudar.
FATOR_ESPACO_PALAVRA = 0.30

ALTURA_SIMBOLO = 64.0          # native do viewBox de simbolo-pleno.svg
GAP_SIMBOLO_TEXTO_H = 14.0     # símbolo → início do wordmark, horizontal
GAP_SIMBOLO_TEXTO_V = 12.0     # símbolo → topo do wordmark, vertical
GAP_LINHA_H = 4.0              # baseline do wordmark → topo das maiúsculas do subtítulo
GAP_LINHA_V = 5.0

# Respiro nos quatro lados de cada lockup — não é um número escolhido, vem da
# própria geometria da marca: a altura de um degrau do alicerce em
# simbolo-pleno.svg (y≈52.79, 55.70, 58.62 na grade nativa de 64 → ~2.91 por
# degrau). Escala com o fator de escala que cada lockup aplica ao símbolo, de
# modo que o respiro pareça o mesmo tamanho relativo nos dois.
ALTURA_DEGRAU = 2.91


def respiro(escala_simbolo: float) -> float:
    return ALTURA_DEGRAU * escala_simbolo


def carregar_outline():
    """`outline-texto.py` tem hífen no nome — não dá para `import` direto."""
    spec = importlib.util.spec_from_file_location("outline_texto", AQUI / "outline-texto.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def altura_maiuscula_px(mod, fonte: str, peso: int, tamanho_px: float) -> float:
    """Altura real das maiúsculas (sCapHeight da fonte), escalada ao corpo pedido.

    Usada para posicionar a baseline: um wordmark todo em caixa-alta não tem
    descendente, então a altura visível do bloco é a altura da maiúscula, não
    o tamanho da fonte inteiro.
    """
    f = mod._carregar(fonte, peso)
    upem = f["head"].unitsPerEm
    cap = f["OS/2"].sCapHeight or f["OS/2"].sTypoAscender
    return cap / upem * tamanho_px


def bbox_texto(mod, texto: str, fonte: str, peso: int,
               tamanho_px: float, tracking_em: float) -> Bbox:
    """Bbox de TINTA real do texto — não a largura de avanço.

    Mesma convenção de coordenadas de `texto_para_path` (baseline em y=0, y
    cresce para baixo): reusa o mesmo `_carregar` e o mesmo transform, só
    troca o pen por um `BoundsPen` para medir a tinta em vez de desenhá-la.
    A largura de avanço (o que `texto_para_path` devolve) inclui o rebaixo
    lateral da fonte — sobra que não é o respiro do lockup; por isso o
    fechamento do viewBox usa esta bbox, não aquela largura.
    """
    f = mod._carregar(fonte, peso)
    upem = f["head"].unitsPerEm
    escala = tamanho_px / upem
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    tracking_u = tracking_em * upem

    caneta_x = 0.0
    xmins, ymins, xmaxs, ymaxs = [], [], [], []
    for ch in texto:
        nome = cmap.get(ord(ch))
        if nome is None:
            raise SystemExit(f"glifo ausente na fonte '{fonte}': {ch!r}")
        bounds = BoundsPen(gs)
        gs[nome].draw(TransformPen(bounds, (escala, 0, 0, -escala, caneta_x * escala, 0)))
        if bounds.bounds:
            xmin, ymin, xmax, ymax = bounds.bounds
            xmins.append(xmin); ymins.append(ymin)
            xmaxs.append(xmax); ymaxs.append(ymax)
        caneta_x += gs[nome].width + tracking_u
    if not xmins:
        return 0.0, 0.0, 0.0, 0.0
    return min(xmins), min(ymins), max(xmaxs), max(ymaxs)


def bbox_simbolo() -> Bbox:
    """Bbox de tinta do símbolo, na grade nativa 0..64.

    O símbolo é só M/L/Z (linhas retas) — os pares de coordenada de cada `d`
    bastam. A caixa NOMINAL do símbolo (0..64) tem ~14% de sobra embutida na
    própria arte da rocha (ela não toca as bordas do seu próprio viewBox);
    usar essa caixa nominal para calcular respiro dobraria essa sobra com a
    margem do lockup — por isso o fechamento usa a tinta medida aqui.
    """
    svg = SIMBOLO_PLENO.read_text(encoding="utf-8")
    xs: list[float] = []
    ys: list[float] = []
    for d in re.findall(r'\sd="([^"]+)"', svg):
        numeros = [float(t) for t in re.findall(r"-?\d+\.?\d*", d)]
        xs.extend(numeros[0::2])
        ys.extend(numeros[1::2])
    if not xs:
        raise SystemExit(f"{SIMBOLO_PLENO}: nenhuma coordenada encontrada em <path d=...>")
    return min(xs), min(ys), max(xs), max(ys)


def conteudo_simbolo() -> str:
    """O miolo de simbolo-pleno.svg, sem o invólucro <svg> nem o <title>.

    O símbolo já traz seus próprios `data-mono` e `var(...)` — o gerador
    resolve isso depois, igual resolve os do wordmark.
    """
    svg = SIMBOLO_PLENO.read_text(encoding="utf-8")
    svg = re.sub(r"<title>.*?</title>\s*", "", svg, flags=re.DOTALL)
    m = re.search(r"<svg\b[^>]*>(.*)</svg>", svg, re.DOTALL)
    if not m:
        raise SystemExit(f"{SIMBOLO_PLENO}: invólucro <svg>...</svg> não encontrado")
    return m.group(1).strip()


def envolver_simbolo(x: float, y: float, escala: float) -> str:
    return (f'<g transform="translate({x:.4f},{y:.4f}) scale({escala:.6f})">'
            f'{conteudo_simbolo()}</g>')


def path_elemento(d: str, x: float, y: float, cor: str) -> str:
    """Palavra pronta como <path>, papel `tinta` — preenchida em currentColor
    na variante de uma cor. Com `traco` a letra viraria contorno vazado e
    ilegível a corpo pequeno; é por isso que o papel é obrigatório aqui.

    `d` já foi calculado com baseline em y=0 e início em x=0 por
    `texto_para_path` — o `translate` na própria peça é quem posiciona,
    sem tocar nos comandos do path.
    """
    return (f'<path data-mono="tinta" fill="{cor}" '
            f'transform="translate({x:.4f},{y:.4f})" d="{d}"/>')


def envolver_svg(largura: float, altura: float, titulo: str, partes: list[str]) -> str:
    corpo = "\n  ".join(partes)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {largura:.4f} {altura:.4f}" fill="none" role="img">\n'
        f'  <title>{titulo}</title>\n'
        f'  {corpo}\n'
        '</svg>\n'
    )


def fechar_com_respiro(bboxes: list[Bbox], resp: float) -> tuple[float, float, float, float]:
    """A partir das bboxes de tinta (já nas coordenadas brutas de layout,
    sem margem), devolve (dx, dy, largura, altura): o deslocamento que leva
    a tinta mais extrema de cada lado a ficar exatamente a `resp` da borda,
    e o tamanho do viewBox que fecha `resp` depois da tinta no lado oposto.
    """
    min_x = min(b[0] for b in bboxes)
    min_y = min(b[1] for b in bboxes)
    max_x = max(b[2] for b in bboxes)
    max_y = max(b[3] for b in bboxes)
    dx, dy = resp - min_x, resp - min_y
    largura = (max_x - min_x) + 2 * resp
    altura = (max_y - min_y) + 2 * resp
    return dx, dy, largura, altura


def montar_horizontal(mod) -> str:
    d_basalt, larg_basalt = mod.texto_para_path("GDR AI", "inter", 800, CORPO_WORDMARK_H, TRACKING_WORDMARK)
    d_id, larg_id = mod.texto_para_path("SOLUTIONS", "inter", 400, CORPO_WORDMARK_H, TRACKING_WORDMARK)
    d_sub, larg_sub = mod.texto_para_path("AI // DATA // APPS", "plex", 500, CORPO_SUBTITULO_H, TRACKING_SUBTITULO)

    bbox_basalt = bbox_texto(mod, "GDR AI", "inter", 800, CORPO_WORDMARK_H, TRACKING_WORDMARK)
    bbox_id = bbox_texto(mod, "SOLUTIONS", "inter", 400, CORPO_WORDMARK_H, TRACKING_WORDMARK)
    bbox_sub = bbox_texto(mod, "AI // DATA // APPS", "plex", 500, CORPO_SUBTITULO_H, TRACKING_SUBTITULO)
    sx0, sy0, sx1, sy1 = bbox_simbolo()

    cap_wordmark = altura_maiuscula_px(mod, "inter", 800, CORPO_WORDMARK_H)
    cap_subtitulo = altura_maiuscula_px(mod, "plex", 500, CORPO_SUBTITULO_H)

    escala_simbolo = ALTURA_SIMBOLO / 64.0
    resp = respiro(escala_simbolo)

    # Layout bruto (sem margem ainda): símbolo na origem, texto posicionado
    # pela largura de AVANÇO (a espaçagem tipográfica certa entre GDR AI e
    # SOLUTIONS depende do avanço, não da tinta).
    espaco_palavras = FATOR_ESPACO_PALAVRA * CORPO_WORDMARK_H
    x_texto = ALTURA_SIMBOLO + GAP_SIMBOLO_TEXTO_H
    x_id = x_texto + larg_basalt + espaco_palavras

    altura_bloco = cap_wordmark + GAP_LINHA_H + cap_subtitulo
    topo_bloco = (ALTURA_SIMBOLO - altura_bloco) / 2
    baseline_palavras = topo_bloco + cap_wordmark
    baseline_subtitulo = baseline_palavras + GAP_LINHA_H + cap_subtitulo

    # Bbox de tinta real da composição bruta inteira → fecha com respiro.
    bboxes = [
        (sx0 * escala_simbolo, sy0 * escala_simbolo, sx1 * escala_simbolo, sy1 * escala_simbolo),
        (x_texto + bbox_basalt[0], baseline_palavras + bbox_basalt[1],
         x_texto + bbox_basalt[2], baseline_palavras + bbox_basalt[3]),
        (x_id + bbox_id[0], baseline_palavras + bbox_id[1],
         x_id + bbox_id[2], baseline_palavras + bbox_id[3]),
        (x_texto + bbox_sub[0], baseline_subtitulo + bbox_sub[1],
         x_texto + bbox_sub[2], baseline_subtitulo + bbox_sub[3]),
    ]
    dx, dy, largura_total, altura_total = fechar_com_respiro(bboxes, resp)

    partes = [
        envolver_simbolo(dx, dy, escala_simbolo),
        path_elemento(d_basalt, x_texto + dx, baseline_palavras + dy, COR_BASALT),
        path_elemento(d_id, x_id + dx, baseline_palavras + dy, COR_ID),
        path_elemento(d_sub, x_texto + dx, baseline_subtitulo + dy, COR_SUBTITULO),
    ]
    titulo = ("GDR AI Solutions — lockup horizontal: símbolo de basalto à esquerda, "
              "wordmark GDR AI SOLUTIONS e o subtítulo AI // DATA // APPS")
    return envolver_svg(largura_total, altura_total, titulo, partes)


def montar_vertical(mod) -> str:
    d_basalt, larg_basalt = mod.texto_para_path("GDR AI", "inter", 800, CORPO_WORDMARK_V, TRACKING_WORDMARK)
    d_id, larg_id = mod.texto_para_path("SOLUTIONS", "inter", 400, CORPO_WORDMARK_V, TRACKING_WORDMARK)
    d_sub, larg_sub = mod.texto_para_path("AI // DATA // APPS", "plex", 500, CORPO_SUBTITULO_V, TRACKING_SUBTITULO)

    bbox_basalt = bbox_texto(mod, "GDR AI", "inter", 800, CORPO_WORDMARK_V, TRACKING_WORDMARK)
    bbox_id = bbox_texto(mod, "SOLUTIONS", "inter", 400, CORPO_WORDMARK_V, TRACKING_WORDMARK)
    bbox_sub = bbox_texto(mod, "AI // DATA // APPS", "plex", 500, CORPO_SUBTITULO_V, TRACKING_SUBTITULO)
    sx0, sy0, sx1, sy1 = bbox_simbolo()

    cap_wordmark = altura_maiuscula_px(mod, "inter", 800, CORPO_WORDMARK_V)
    cap_subtitulo = altura_maiuscula_px(mod, "plex", 500, CORPO_SUBTITULO_V)

    escala_simbolo = ALTURA_SIMBOLO / 64.0
    resp = respiro(escala_simbolo)

    # Layout bruto: cada linha (símbolo, wordmark, subtítulo) centralizada
    # pela largura de AVANÇO contra o lado mais largo — igual antes, sem
    # margem ainda.
    espaco_palavras = FATOR_ESPACO_PALAVRA * CORPO_WORDMARK_V
    largura_wordmark = larg_basalt + espaco_palavras + larg_id
    lado_conteudo = max(ALTURA_SIMBOLO, largura_wordmark, larg_sub)

    x_simbolo = (lado_conteudo - ALTURA_SIMBOLO) / 2
    x_wordmark = (lado_conteudo - largura_wordmark) / 2
    x_id = x_wordmark + larg_basalt + espaco_palavras
    x_subtitulo = (lado_conteudo - larg_sub) / 2

    baseline_palavras = ALTURA_SIMBOLO + GAP_SIMBOLO_TEXTO_V + cap_wordmark
    baseline_subtitulo = baseline_palavras + GAP_LINHA_V + cap_subtitulo

    # Bbox de tinta real da composição bruta inteira → fecha com respiro.
    # Repare que o fechamento recentra tudo: `dx` desloca símbolo, wordmark
    # e subtítulo juntos pela MESMA quantidade, então a centralização entre
    # eles (calculada acima contra `lado_conteudo`) não muda — só ganha
    # `resp` de moldura ao redor do conjunto inteiro.
    bboxes = [
        (x_simbolo + sx0 * escala_simbolo, sy0 * escala_simbolo,
         x_simbolo + sx1 * escala_simbolo, sy1 * escala_simbolo),
        (x_wordmark + bbox_basalt[0], baseline_palavras + bbox_basalt[1],
         x_wordmark + bbox_basalt[2], baseline_palavras + bbox_basalt[3]),
        (x_id + bbox_id[0], baseline_palavras + bbox_id[1],
         x_id + bbox_id[2], baseline_palavras + bbox_id[3]),
        (x_subtitulo + bbox_sub[0], baseline_subtitulo + bbox_sub[1],
         x_subtitulo + bbox_sub[2], baseline_subtitulo + bbox_sub[3]),
    ]
    dx, dy, lado, altura_total = fechar_com_respiro(bboxes, resp)

    partes = [
        envolver_simbolo(x_simbolo + dx, dy, escala_simbolo),
        path_elemento(d_basalt, x_wordmark + dx, baseline_palavras + dy, COR_BASALT),
        path_elemento(d_id, x_id + dx, baseline_palavras + dy, COR_ID),
        path_elemento(d_sub, x_subtitulo + dx, baseline_subtitulo + dy, COR_SUBTITULO),
    ]
    titulo = ("GDR AI Solutions — lockup vertical: símbolo de basalto no topo, "
              "wordmark GDR AI SOLUTIONS e o subtítulo AI // DATA // APPS centralizados")
    return envolver_svg(lado, altura_total, titulo, partes)


def main() -> int:
    if not SIMBOLO_PLENO.exists():
        print(f"faltando {SIMBOLO_PLENO}", file=sys.stderr)
        return 1

    mod = carregar_outline()

    horizontal = montar_horizontal(mod)
    vertical = montar_vertical(mod)

    saida_h = FONTE_DIR / "lockup-horizontal.svg"
    saida_v = FONTE_DIR / "lockup-vertical.svg"
    saida_h.write_text(horizontal, encoding="utf-8")
    saida_v.write_text(vertical, encoding="utf-8")
    print(f"  ✓ {saida_h.relative_to(AQUI)}")
    print(f"  ✓ {saida_v.relative_to(AQUI)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
