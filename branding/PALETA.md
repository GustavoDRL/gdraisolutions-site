# Paleta Basalt ID — Guia de Uso

**Direção:** Geodo Completo · adotada em 2026-09-04
**Fonte da verdade:** [`tokens.css`](tokens.css) — nada de cor mora fora daqui
**Estudo que levou a ela:** [`references/paleta-cores/ESTUDO-2026-09-04-dez-basaltos.md`](references/paleta-cores/ESTUDO-2026-09-04-dez-basaltos.md)

---

## Como mudar a paleta

Edite `tokens.css` e rode:

```bash
python3 desenho_do_produto/branding/01-basalt-id/verificar-tokens.py
python3 desenho_do_produto/branding/01-basalt-id/migracao/parametrizar-telas.py --aplicar
python3 Front/TELAS/_navegador/gerar.py
```

O primeiro comando confere que os contrastes continuam passando. O segundo
propaga a cópia para `Front/TELAS/_tokens/tokens.css`, que é o que as telas leem.
O terceiro regenera o navegador de revisão.

**As telas não têm cor própria.** Todas consomem `var(--token)`. Trocar o verde
da marca em 68 telas é editar uma linha.

---

## As sete vozes, e o cargo de cada uma

A paleta sai da sequência de cristalização de um geodo da Formação Serra Geral —
o basalto da Bacia do Paraná, de fora para dentro. Cada família mineral tem **um
cargo**. Cor não se escolhe por gosto na hora de usar: se escolhe pelo trabalho.

| Família | Cargo | Nunca faz |
|---|---|---|
| **Basalto** | A matriz: fundo, superfície, borda | Nunca é conteúdo |
| **Celadonita** | O limite: a borda que separa algo do resto | Nunca preenche |
| **Olivina** | A marca: ação, confirmação, o que se toca | Nunca é decoração |
| **Ágata** | Os dados: séries de gráfico, ilustração, aviso | Nunca é ação |
| **Ametista** | O precioso — **e é escasso** | Nunca é rotina |
| **Hematita** | A oxidação: erro, risco, destruição | Nunca é aviso leve |
| **Sílica** | O papel: texto no escuro, fundo no claro | — |

---

## Qual token usar

### Superfícies

| Token | Quando |
|---|---|
| `--bg-sunken` | O que fica atrás do aparelho ou do modal |
| `--bg-canvas` | O fundo da tela |
| `--bg-field` | Campo de entrada |
| `--bg-surface` | Painel, cartão, faixa de nota |
| `--bg-elevated` | O que está por cima de um painel |

### Bordas

| Token | Quando |
|---|---|
| `--border-default` | Divisória, contorno de cartão |
| `--border-strong` | Contorno de controle (campo, botão) |
| `--border-dashed` | Tracejado, marcador de vazio |
| `--border-edge` | Celadonita — o limite de um selo, uma cápsula, uma prova |

### Texto

Contraste no tema escuro, por superfície — um único número por token esconde
que nem toda superfície é igual. Foi assim que `--text-tertiary` a 4,75:1
"sobre o canvas" sobreviveu reprovando a 4,19:1 sobre `--bg-surface`, sem que
nenhum verificador acusasse (`verificar-tokens.py` só testava contra
`--bg-canvas`; ver `verificar-tokens.py` e `verificar-contraste-telas.py`).

| Token | canvas | field | sunken | surface | elevated | Quando |
|---|---|---|---|---|---|---|
| `--text-primary` | 17.19:1 | 16.41:1 | 17.73:1 | 15.18:1 | 13.34:1 | Todo texto que precisa ser lido |
| `--text-secondary` | 6.58:1 | 6.28:1 | 6.79:1 | 5.81:1 | 5.10:1 | Legenda, data, apoio |
| `--text-tertiary` | 4.75:1 | 4.53:1 | 4.90:1 | **4.19:1 REPROVA** | **3.68:1 REPROVA** | O mínimo que ainda passa em AA — só nas três primeiras |

> **`--text-tertiary` só sobre `--bg-canvas`, `--bg-field` ou `--bg-sunken`.**
> Sobre `--bg-surface` ou `--bg-elevated`, use `--text-secondary` — é o caso
> de rodapé e rótulo de seção dentro de um painel: conteúdo que já era
> secundário, não terciário. Não existe um quarto nível abaixo de
> `--text-tertiary`; se um texto precisa ser mais apagado, ele não deveria
> estar na tela.

#### Onde cada token de texto pode viver

A regra acima é só metade da matriz — a outra metade mora no tema claro, e é
outro token que sofre lá. `--bg-sunken` no claro não é uma superfície de
leitura: é o que fica atrás do aparelho ou do modal, mais escura de propósito
para dar profundidade, não para receber texto secundário. Medido: `--text-
secondary` cai a 4,45:1 e `--text-tertiary` a 4,23:1 sobre ela — os dois abaixo
do piso 4,5:1. Se um texto precisa aparecer sobre `--bg-sunken` no claro, é
`--text-primary` (13,52:1 ali), não um dos dois apagados.

| Tema | Token | Pode pousar sobre | Não pode — use no lugar |
|---|---|---|---|
| Escuro | `--text-tertiary` | `--bg-canvas`, `--bg-field`, `--bg-sunken` | `--bg-surface`, `--bg-elevated` → `--text-secondary` |
| Escuro | `--text-secondary`, `--text-primary` | qualquer superfície | — |
| Claro | `--text-secondary` | `--bg-canvas`, `--bg-field`, `--bg-surface`, `--bg-elevated` | `--bg-sunken` → `--text-primary` |
| Claro | `--text-tertiary` | `--bg-canvas`, `--bg-field`, `--bg-surface`, `--bg-elevated` | `--bg-sunken` → `--text-primary` |
| Claro | `--text-primary` | qualquer superfície, incluindo `--bg-sunken` | — |

Os quatro pares proibidos (as duas células "REPROVA" da tabela acima, mais
estas duas do tema claro) estão declarados em `PROIBIDOS`, em
`verificar-tokens.py` — não removidos do código, checados para continuarem
reprovando. **`verificar-tokens.py` e `verificar-contraste-telas.py` cobrem
metades diferentes do mesmo problema:** um diz quais pares são legais (e
quais são proibidos por contrato), o outro diz se alguma tela usou um par
ilegal de fato. Nenhum dos dois sozinho pegava os 37 casos que motivaram esta
tabela — precisava dos dois juntos.

**Nunca use `opacity` para apagar texto — troque de token.** O console e o
OPS já tinham registrado (em `_console/PENDENCIAS.md` e `_ops/PENDENCIAS.md`)
que `opacity` sobre um fundo saturado de marca dilui fundo e tinta juntos e
afoga o piso; o app não tem casca compartilhada, então o mesmo defeito
apareceu solto, tela a tela, sem receita de casca para herdar. Achado em
2026-09-07 em dois artboards, cada um por uma causa diferente:

- `APP-SYS-05`: `.share-btn-off { color: var(--text-secondary); opacity: 0.6; }`
  compunha para `rgb(90,97,106)` sobre `--bg-canvas`, 3,07:1 (piso 4,5) —
  `opacity` estava fazendo o trabalho que já existe como token: `--text-
  tertiary` sozinho (sem `opacity`) já é a versão apagada de `--text-
  secondary` e passa em 4,75:1 sobre `--bg-canvas` (ver tabela acima).
  Corrigido trocando `opacity: 0.6` por `color: var(--text-tertiary)`.
- `APP-COF-02-estado-excluir`: `.body { opacity: 0.35; }` esmaecia o
  conteúdo por trás de um `.backdrop` que já é `rgba(...,0.52)` cobrindo o
  `.frame` inteiro — dupla atenuação, mesmo padrão do `.overlay` do console
  (ver `_console/PENDENCIAS.md`), só que sem casca para ter corrigido isso
  uma vez por todas. Pior nó a 2,97:1. Corrigido removendo o `opacity` do
  `.body`; o `.backdrop` sozinho já esmaece corretamente.

Quem escrever a próxima tela de app: se um elemento precisa parecer "não
clicável agora" ou "fora de foco atrás de um modal", a resposta é sempre um
token mais apagado (`--text-tertiary`, `--text-secondary`, `--bg-elevated`)
ou o `.backdrop`/`.overlay` que já existe — nunca `opacity` solto no
elemento ou num ancestral dele.

### Marca

| Token | Quando |
|---|---|
| `--brand-fill` | **Fundo** de botão primário, estado ligado, passo concluído |
| `--brand-fill-ink` | A tinta **sobre** `--brand-fill`. Sempre esta, nunca sílica |
| `--brand-on-bg` | **Texto** de marca: link, ícone, número em círculo |
| `--brand-focus` | Anel de foco, hover |
| `--brand-track` | Trilho de interruptor ligado |
| `--brand-tint` | Fundo tênue de destaque |

> **A regra que não se quebra.** O botão primário é **fundo claro com tinta
> escura**. A construção anterior — fundo escuro com texto sílica — dava 3.71:1 e
> reprovava em AA nas 882 ocorrências espalhadas pelo produto. Trocar
> `--brand-fill-ink` por `--text-primary` reintroduz exatamente esse defeito.

### O precioso

| Token | Quando |
|---|---|
| `--precious` | Prova criptográfica selada, identidade atestada |
| `--precious-tint` | O fundo tênue do mesmo momento |

> **A ametista é escassa por regra.** Se ela aparecer em mais de um lugar por
> tela, está sendo usada errado. Ela também é a única cor da paleta vizinha da de
> um concorrente direto (o violeta da Serasa Experian) — a raridade de uso é o
> que a mantém distinta. Nunca use como cor primária.

### Estados

| Token | Quando |
|---|---|
| `--state-ok` | Confirmado, validado, verificado |
| `--state-warn` / `-bg` / `-border` | Em análise, pendente, atenção |
| `--state-danger` / `-bg` / `-border` | Erro, risco, expirado |
| `--state-danger-fill` + `--state-danger-fill-ink` | Botão de ação destrutiva |

### Dados

`--data-1` a `--data-5`, nesta ordem. São as bandas de ágata mais a olivina e a
ametista, escolhidas para se distinguirem entre si e passarem sobre o fundo
(6.30:1 a 8.11:1). Gaste na ordem — não escolha a série pela cor que combina.

---

## Os dois temas

O escuro é o padrão do produto. O claro existe, está completo e passa em AA nos
mesmos pares. Um componente que consome só tokens semânticos funciona nos dois
sem `if`.

**Não escreva cor dentro de um bloco `[data-theme]`.** Todos os tokens são
declarados no `:root` antes de qualquer tema redefinir — cor que só existe dentro
de um tema desaparece no outro.

---

## O que garante que isto continue verdadeiro

| Comando | O que checa |
|---|---|
| `verificar-tokens.py` | Cada par texto/fundo passa em AA, nos dois temas e em cada superfície; superfícies e bordas se distinguem; e os quatro pares de `PROIBIDOS` continuam reprovando de fato |
| `verificar-telas.py` | Nenhuma tela usa cor que não exista em `tokens.css` |
| `migracao/parametrizar-telas.py --simular` | Nenhum `var()` usado sem definição; todo artboard aponta para os tokens |
| `verificar-contraste-telas.py` | Contraste real, composto num Chrome de verdade, de cada nó de texto visível em cada artboard — pega o que os três de cima não alcançam: token certo usado no par errado dentro de uma tela específica |
| `verificar-marca.py` | A marca (`assets/marca/`) não diverge da paleta em silêncio: cor fora de `tokens.css`, contorno sem contraste no tema do arquivo, `<text>` vivo, id de gradiente sem prefixo, orçamento de nós estourado, acessibilidade e a escassez da ametista no nível reduzido — nove regras, ver [`MARCA.md`](MARCA.md) |
| `verificar-casca-console.py` | os 71 artboards do console e os 2 esqueletos usam a casca canônica; `--fixtures` prova que cada regra reprova |
| `verificar-casca-ops.py` | os 29 artboards da operação interna e o esqueleto usam a casca canônica de OPS; `--fixtures` prova que cada uma das onze regras reprova |
| `verificar-casca-web.py` | os 9 artboards da web hospedada (`WEB-B2B-*`) e o esqueleto usam a casca canônica derivada do esqueleto mobile do app; `--fixtures` prova que cada regra reprova |
| `Front/TELAS/_navegador/auditar.py --todos` | as quatro fontes de navegação de cada tela (tabela `Transições de saída`, bullet `Vai para`, bullet `Vem de` do destino e diagrama Mermaid do módulo) contam a mesma história nos quatro produtos; `--fixtures` prova que cada regra do gate reprova |

Rode todos antes de fechar qualquer mudança de cor. Foi a ausência de um teste
assim que deixou três paletas divergirem em silêncio até 2026-09-04, foi a
ausência do penúltimo que deixou texto a 1,22:1 sobreviver a essa migração
inteira, e foi a ausência do último que deixou a marca ser o quarto lugar a
divergir — pelo mesmo motivo, no diretório da própria marca.

O sétimo, `auditar.py`, é o único que não é de cor: ele cobre a outra metade da
especificação de tela — para onde cada uma leva. Entrou pelo mesmo motivo dos
seis de cima, e a medição é do mesmo tamanho: as quatro fontes de navegação eram
escritas à mão, nada no repositório as comparava, e a divergência tinha crescido
calada até **173 achados** de LINK ERRADO e TELA FALTANDO (69 APP, 72 CON,
28 OPS, 4 WEB) quando foram contados pela primeira vez, em 2026-09-07. Rode-o
antes de fechar qualquer mudança em `FLUXO-TELAS.md`; o contrato das regras está
em `docs/planos/2026-09-02-mapa-de-telas/CONTRATO-NAVEGACAO.md`.
