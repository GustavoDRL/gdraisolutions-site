# Marca Basalt ID — guia de uso

**Direção:** o penedo geodo, fase 13 · adotada em 2026-09-06
**Fonte da verdade:** [`assets/marca/fonte/`](assets/marca/fonte/) — as quatro fontes
parametrizadas por token; os arquivos concretos em [`assets/marca/`](assets/marca/)
são gerados a partir delas, nunca editados à mão
**O que decidiu isto:** [`docs/superpowers/specs/2026-09-06-marca-geodo-design.md`](../../../docs/superpowers/specs/2026-09-06-marca-geodo-design.md) ·
genealogia completa em [`DOCUMENTACAO-ESCOLHA-LOGOTIPO.md`](DOCUMENTACAO-ESCOLHA-LOGOTIPO.md)
**O que garante que isto continue verdadeiro:** `verificar-marca.py` — nove regras,
cada uma amarrada a um defeito real da marca anterior. `python3 verificar-marca.py`
sai 0 com os 17 arquivos do manifesto.

---

## 1. Qual arquivo em qual contexto

| Contexto | Arquivo | Por quê |
|---|---|---|
| Navegação do app (barra de abas, 16–32px, tema escuro do produto) | [`assets/marca/simbolo-reduzido-escuro.svg`](assets/marca/simbolo-reduzido-escuro.svg) | O produto é escuro por padrão; abaixo de 32px o nível certo é o reduzido, nunca o pleno |
| Cabeçalho da landing | [`assets/marca/lockup-horizontal-escuro.svg`](assets/marca/lockup-horizontal-escuro.svg) | Contexto largo pede o lockup inteiro — símbolo, wordmark e subtítulo |
| Favicon | [`assets/marca/favicon.svg`](assets/marca/favicon.svg) | É literalmente [`assets/marca/simbolo-reduzido-escuro.svg`](assets/marca/simbolo-reduzido-escuro.svg); navegadores atuais leem SVG na aba |
| Aba do navegador (fallback sem suporte a SVG) | [`assets/marca/favicon.ico`](assets/marca/favicon.ico) | Contém 16/32/48 rasterizados do reduzido, para o que o `.svg` não cobre |
| Ícone de aplicativo iOS | [`assets/marca/apple-touch-icon.png`](assets/marca/apple-touch-icon.png) | 180px, fundo opaco com ~12% de respiro — iOS não respeita transparência |
| PWA (ícone instalável) | [`assets/marca/maskable-512.png`](assets/marca/maskable-512.png) | 512px, área segura de 80%; o sistema recorta o resto conforme a máscara do aparelho |
| Documento impresso (papel timbrado, PDF, capa) | [`assets/marca/lockup-vertical-claro.svg`](assets/marca/lockup-vertical-claro.svg) | Papel é fundo claro por padrão; o lockup vertical cabe num cabeçalho estreito |
| Carimbo de uma cor | [`assets/marca/simbolo-pleno-mono.svg`](assets/marca/simbolo-pleno-mono.svg) | Uma tinta só, sem gradiente e sem tema — o teste mais duro do desenho, ver §4 |

Cada símbolo e lockup existe nos três temas com o mesmo nome trocando o sufixo
(`-escuro`, `-claro`, `-mono`) — use a tabela acima para o nível e troque o sufixo
pelo tema do fundo real. Para tamanhos fixos em vez de vetor (e-mail, apresentação
sem suporte a SVG), a escada já renderizada está em
[`assets/marca/png/`](assets/marca/png/): de [`assets/marca/png/marca-16.png`](assets/marca/png/marca-16.png)
até [`assets/marca/png/marca-512.png`](assets/marca/png/marca-512.png).

---

## 2. Os dois níveis, e por que existem dois desenhos

| Nível | `viewBox` | Usar a partir de | Alicerce | Facetas na silhueta | Teto de nós | Degradê |
|---|---|---|---|---|---|---|
| **Pleno** | `0 0 64 64` | 64px | 2 degraus | até 5 | 16 | sim, só na faceta de sombra |
| **Reduzido** | `0 0 24 24` | 16 a 32px | 1 degrau | até 2 | 10 | não |

O reduzido é a grade dos 34 ícones ([`ICONES.md`](ICONES.md)) — a marca senta na
navegação como mais um membro da família, não como um corpo estranho maior.

**O reduzido não é o pleno reescalado.** É um desenho próprio, com menos
informação de propósito:

- **Um degrau de alicerce em vez de dois.** Dois degraus a 16–32px viravam três
  riscos escuros desconectados, flutuando sob a pedra — a base que devia
  transmitir assentamento lia como lasca solta.
- **No máximo duas facetas**, contra até cinco no pleno. Facetas em tons
  próximos da mesma família mineral colapsam visualmente antes de colapsar
  estruturalmente; duas é o que sobra distinguível a 16px.
- **≤10 nós**, contra ≤16 no pleno — o mesmo princípio do teto de 7 nós dos
  ícones, com o valor ajustado ao próprio nível (`verificar-marca.py`, regra 5,
  reprova o que passar disso).
- **Sem degradê.** Um gradiente a 16–24px não lê como profundidade, lê como
  ruído.

**O pleno vira caroço abaixo de 64px — isto foi medido, não é opinião.**
`verificar-marca.py --contato` produz
[`references/marca/contato-de-tamanhos.png`](references/marca/contato-de-tamanhos.png):
a marca real, nos dois fundos, em 16/24/32/64/128px. Foi esse render — não uma
régua teórica — que expôs o defeito equivalente na marca anterior (ver
[`DOCUMENTACAO-ESCOLHA-LOGOTIPO.md`](DOCUMENTACAO-ESCOLHA-LOGOTIPO.md), fase 13):
cinco facetas de tom vizinho, nítidas a 64px, colapsam num borrão cinza-esverdeado
assim que a área disponível não segura mais a distinção entre elas. Abaixo de
64px, use sempre o reduzido — nunca o pleno encolhido.

---

## 3. Respiro

O respiro dos lockups é a altura de um degrau do alicerce na grade nativa do
pleno: **`y≈52.79 → 55.70 → 58.62` na grade de 64, ou seja ~2,91 unidades por
degrau.** Não é um número escolhido à parte — é lido direto da geometria da
própria marca (`ALTURA_DEGRAU = 2.91` em `montar-lockup.py`) e multiplicado pelo
fator de escala que cada lockup aplica ao símbolo, para que o respiro pareça do
mesmo tamanho relativo em qualquer composição.

Esse valor já está embutido no `viewBox` de `lockup-horizontal-*.svg` e
`lockup-vertical-*.svg` — a folga nas quatro bordas mede exatamente `respiro()`
a partir da caixa de tinta real da composição inteira (símbolo + wordmark +
subtítulo, o que for mais extremo em cada lado), não da caixa nominal de nenhuma
peça isolada. Como a medida vem da própria marca, ela escala junto com qualquer
mudança de proporção do desenho e não pede recalibração manual.

---

## 4. Os três temas

| Tema | Sufixo | O que muda |
|---|---|---|
| Escuro | `-escuro` | Padrão do produto. Facetas em tons de basalto escuro; degradê cinza → verde metálico máfico → carvão na faceta de sombra; traço em sílica |
| Claro | `-claro` | Facetas em tons de basalto claros o bastante para contraste sobre papel; traço em tinta de rocha, não em sílica |
| Mono | `-mono` | Uma cor só, via `currentColor`. Facetas somem (viram vazadas); sobram silhueta, traço e alicerce |

**O traço resolve por tema — é o que impede o contorno de sumir.** Os arquivos
usam `var(--text-primary, …)` em vez de um hex fixo:

- **No escuro, é sílica** (`--raw-silica-100`, `#F4F2EC`) — idêntico ao contorno
  do Met-11. Contra `--bg-canvas` escuro dá **17,19:1**.
- **No claro, é tinta de rocha** (`--raw-basalt-900`, `#0B0F12`), não sílica.
  Contra `--bg-canvas` claro dá **15,43:1**.

Os dois números vêm do mesmo `verificar-tokens.py` que valida o resto da
paleta. A marca antiga usava sílica fixa nos dois temas: sobre o fundo claro que
o próprio brand book recomendava, isso dava **1,00:1** — o contorno e o wordmark
literalmente desapareciam, porque `#F4F2EC` sobre `#F4F2EC` não tem contraste
nenhum por definição.

Na variante mono, cada forma carrega um papel via `data-mono` que
`gerar-marca.py` interpreta: `traco` vira contorno em `currentColor`; `tinta`
vira preenchimento em `currentColor` (usado pelo wordmark); `massa` fica vazada,
some do desenho; `vazio` é removida por completo. Uma marca preenchida com
gradiente e onze cores cravadas não passaria nesse teste — reduzir a uma cor só
é o que prova que a geometria carrega a identidade sozinha, sem depender da
paleta.

---

## 5. Usos proibidos

| Não faça | Defeito real que isso reintroduz |
|---|---|
| Recolorir fora dos tokens de `tokens.css` | Foram 10 das 11 cores do símbolo antigo fora da paleta — só `#F4F2EC` sobrevivia |
| Usar o pleno abaixo de 64px | Vira caroço — medido em `references/marca/contato-de-tamanhos.png`, ver §2 |
| Reescalar o pleno no lugar do reduzido | O reduzido não é o pleno menor: perde um degrau, duas facetas e o teto de nós de propósito. Reescalar o pleno devolve o degrau duplo que colapsa a 16–32px |
| Reintroduzir o contorno sílica fixo | 1,00:1 no tema claro — o contorno e o wordmark somem, ver §4 |
| Converter o wordmark de volta para `<text>` | Posição calculada contra a métrica da Inter; sem a fonte instalada, as palavras deslocam — foi o defeito do lockup anterior |
| Servir uma variante `mono` por `<img src>` | `<img>` carrega o SVG como **documento separado**, e `currentColor` não atravessa essa fronteira — ele cai para preto. Medido nos ícones: um `<img>` de ícone sobre `#0B0F12` rendeu luminância 0,0466, ou seja, o próprio fundo. As quatro variantes `-mono` da marca usam `currentColor` por desenho; num `<img>` elas somem. Use-as **embutidas** no HTML, ou escolha `-escuro`/`-claro`, que têm cor resolvida |
| Engrossar o traço para compensar o tema claro | O peso atual (1,39 no pleno, 0,85 no reduzido) é o que tirou o contorno de "adesivo" colado por cima e o pôs em "gume" — a aresta que a própria faceta faria se fosse cortada. Engrossar para dar mais contraste no claro devolve o adesivo |

---

## 6. Como mudar a marca

Nesta ordem — cada passo consome o anterior:

```bash
.venv-marca/bin/python montar-lockup.py   # 1. remonta os lockups: wordmark em path,
                                           #    posição calculada, respiro embutido
python3 gerar-marca.py                    # 2. lê tokens.css e emite os 17 arquivos
                                           #    concretos a partir das 4 fontes
python3 verificar-marca.py --contato      # 3. valida as nove regras e gera a
                                           #    folha de tamanhos
```

O primeiro passo só precisa rodar quando a geometria do símbolo, o texto do
wordmark ou a tipografia mudam — `montar-lockup.py` depende de `fontTools`, por
isso o `.venv-marca` próprio. O segundo é o que de fato traduz token em hex: se
só a paleta mudou (nenhuma geometria), rodar só o segundo e o terceiro basta.

**`--contato` gera a folha de tamanhos, e é o juízo humano que nenhum script
substitui.** O verificador prova que nenhuma regra mecânica foi quebrada — cor
fora da paleta, nó demais, contraste insuficiente — mas não decide se a marca
ainda é legível a 16px depois de uma mudança de geometria. Isso só um olho
humano decide, olhando `references/marca/contato-de-tamanhos.png`. Foi exatamente esse render
que expôs o defeito do favicon anterior antes de qualquer regra mecânica
existir para pegá-lo.
