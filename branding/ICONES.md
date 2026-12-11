# Ícones Basalt ID — sistema e fila

**Iniciado em 2026-09-04.** Conjunto anterior arquivado em
[`historico/05-icones-pre-geodo/`](../../../historico/05-icones-pre-geodo/) —
lá está por que foi refeito.

- **Demo de avaliação:** [`references/icones/demo-icones.html`](references/icones/demo-icones.html)
- **Arquivos:** [`assets/icons/`](assets/icons/) — **34 ícones**
- **Paleta:** os ícones não têm cor própria; herdam via `currentColor`. Ver [`PALETA.md`](PALETA.md)

---

## O sistema

### Regras que não se quebram

| Regra | Valor | Por quê |
|---|---|---|
| Grid | `24×24` | Um só. O conjunto anterior tinha quatro (20, 24, 64) e nada alinhava |
| Área viva | `20×20`, margem de 2 | Dá respiro óptico e evita que o traço encoste na borda ao escalar |
| Traço | `1.5` | Constante. Não engrossa em ícone "mais importante" |
| Cor | `currentColor`, **zero hex** | Cor cravada foi o que quebrou o conjunto anterior na migração de paleta |
| Junção | `miter` | **Facetada, não arredondada** — é a decisão de identidade, ver abaixo |
| Terminal livre | `round` | Ponta de linha que morre no vazio |
| Terminal em junção | `butt` | **Linha que morre dentro de outra.** Ver abaixo |
| Preenchimento | `none` | Só contorno. Preenchido é ilustração, não ícone |

### A junção facetada é a assinatura

O brand book descreve a marca por **facetas em ângulo** e **colunas de
resfriamento** — basalto se parte em ângulo, não em curva (ver
[`BRAND-BOOK.md`](BRAND-BOOK.md) §3). Um conjunto de ícones com cantos
arredondados seria o conjunto de qualquer produto.

Por isso `stroke-linejoin="miter"`: **onde duas linhas se encontram, o encontro é
uma quina.** É o detalhe que faz o ícone parecer desta marca a 24px, e é a única
liberdade que o sistema gasta.

O hexágono é a forma recorrente dos conceitos de identidade (cofre, identidades,
prova) — vem da coluna basáltica vista de cima. **Não vem do símbolo do
logotipo:** o símbolo é um penedo irregular — uma escarpa facetada, não um
hexágono (ver [`MARCA.md`](MARCA.md)) — e nunca foi hexagonal desde a primeira
das 12 fases de exploração. O parentesco real entre os ícones e o símbolo não é
a forma; é a junção facetada em `miter`, a família cromática (tons de basalto e
o `--border-edge` de celadonita) e a linguagem de facetas que os dois
compartilham.

### Ponta redonda só em linha que termina no vazio

A ponta arredondada se projeta **meio traço (0.75) para fora** do ponto final,
na direção contrária da linha. Numa linha solta isso é o acabamento; numa linha
que **morre dentro de outra**, o arredondamento vaza para além da junção e
aparece como uma saliência — no `prova-selada` as facetas da coroa pareciam
escapar por cima da mesa.

A regra: **ponta livre é `round`; ponta que encosta em outra linha é `butt`.**

Há uma exceção que dispensa o `butt`: quando a linha encosta **perpendicular** no
meio de outra, o traço da linha alvo (0.75 de meia-largura) cobre exatamente o
arredondamento. É o caso dos dentes do `chave`.

Auditado no conjunto inteiro: 20 pontas com o defeito em 7 ícones — `aparelho`,
`copiar`, `empresa`, `excluir`, `prova-selada`, `senha` corrigidos; `chave`
dispensado pela exceção acima.

### O que um ícone não faz

- Não carrega cor semântica. Verde de confirmado vem do token na volta do ícone.
- Não passa de **7 nós**. Acima disso não sobrevive a 20px.
- Não repete o rótulo ao lado. Se o texto já diz "Excluir", o ícone acrescenta
  reconhecimento, não redundância.

---

## Todo ícone novo nasce aqui

**Sem exceção — inclusive o que é "só da landing".** Foi exatamente essa exceção
que produziu o estado corrigido em 2026-09-06: a landing tinha um conjunto
próprio (preenchido, multicolorido, em quatro `viewBox` diferentes, com hex
cravado), e quando ele foi arquivado a página ficou com **10 referências
quebradas**. Dois conjuntos incompatíveis custam mais que o ícone que faltava.

A regra vale para qualquer superfície: app, console, ops, landing, slide, PDF.
Se precisa de um ícone e ele não existe em `assets/icons/`, ele é **criado
aqui**, entra no conjunto e passa a servir a todos.

**Antes de criar, procure reaproveitar.** Um conjunto vale pela consistência,
não pelo tamanho. Cinco dos dez buracos de 2026-09-06 já tinham equivalente
pronto (`check-mineral`→`verificado`, `hero-escudo-cpf`→`escudo-cpf`,
`hero-cofre-vault`→`cofre`, `selo-prisma`→`prova-selada`, `chave-zk`→`chave`);
só quatro desenhos novos foram de fato necessários.

### O checklist mínimo

| # | Verificar | Como |
|---|---|---|
| 1 | `viewBox="0 0 24 24"` | Um grid só |
| 2 | Área viva `20×20` | Coordenadas entre ~3.4 e ~20.6; o traço não pode encostar na borda |
| 3 | `stroke-width="1.5"` | Constante, sem exceção de "ícone importante" |
| 4 | `stroke="currentColor"` | **Zero hex.** `grep '#[0-9A-Fa-f]\{6\}' assets/icons/*.svg` tem de vir vazio |
| 5 | `stroke-linejoin="miter"` | A quina é a assinatura |
| 6 | `stroke-linecap="butt"` em ponta que morre dentro de outra linha | Ver a exceção do perpendicular acima |
| 7 | `fill="none"` | Contorno, não ilustração |
| 8 | ≤ 7 nós por traçado | Acima disso não sobrevive a 20px |
| 9 | Não repete o rótulo ao lado | O ícone acrescenta reconhecimento, não redundância |
| 10 | **Verificação visual** | Obrigatória — abaixo |

### A verificação visual não é opcional

Régua nenhuma pega ponta vazando, contra-forma fechando ou parentesco quebrado.
Renderize e **olhe**:

```bash
cd desenho_do_produto/branding/01-basalt-id
# currentColor vira preto fora do navegador: troque só na cópia de trabalho
sed 's/currentColor/#EDEBE5/' assets/icons/NOVO.svg > /tmp/i.svg
for s in 200 24 20 16; do
  rsvg-convert -w $s -h $s -b '#0B0F12' /tmp/i.svg -o /tmp/i-$s.png
  magick /tmp/i-$s.png -filter point -resize 200x200 /tmp/z-$s.png
done
magick /tmp/z-200.png /tmp/z-24.png /tmp/z-20.png /tmp/z-16.png +append /tmp/cmp.png
```

Três perguntas, nessa ordem:

1. **A 20px ainda diz o que é?** É o critério que mais reprova.
2. **A junção facetada aparece?** Se some, o ícone virou genérico.
3. **Alguma ponta arredondada vaza para fora de uma junção?**

Depois, o mesmo tratamento em **três ícones já aprovados**, lado a lado. Se o
novo parecer de outro conjunto, está errado — mesmo que passe nas dez linhas
acima.

### Onde o ícone é consumido

`currentColor` só funciona se o SVG estiver **no mesmo documento** que define a
cor. Dentro de um `<img src="...svg">` o arquivo é outro documento: `currentColor`
cai para o preto inicial e o ícone some no fundo escuro (medido em 2026-09-06 —
era como a landing pretendia consumi-los). Por isso:

- **Embuta o `<svg>`** no HTML/JSX e deixe a cor vir do token da volta
  (`color: var(--brand-on-bg)` para ícone sobre fundo).
- Marque a origem com `data-icone="assets/icons/NOME.svg"`, para que o arquivo
  continue sendo a fonte e a referência siga verificável.
- Dê `role="img"` e `aria-label` que digam **o significado**, nunca o nome do
  arquivo.

---

## A fila, e de onde ela saiu

A ordem **não é palpite**: é a frequência medida nos 68 artboards do app. Os
ícones mais usados de qualquer interface — chevron, voltar, fechar — apareceram
naturalmente no topo, porque são de fato os que este produto mais usa.

Trabalho em **ciclos de 5**. Um ícone aprovado sai da demo e dá lugar ao próximo
da fila.

### Ciclo 1 — a espinha dorsal *(aprovado)*

As quatro abas são uma **família**: só funcionam se desenhadas juntas, porque
convivem lado a lado na barra inferior de toda tela raiz. O chevron entra junto
por ser o elemento mais usado do produto.

| # | Ícone | Evidência | O que resolve |
|---|---|---|---|
| 1 | `cofre` | aba · 50 menções | A home. Hexágono com núcleo — o prisma e o dado protegido |
| 2 | `identidades` | aba · 89 menções | As personas. Hexágonos empilhados |
| 3 | `atividade` | aba · 29 menções | O histórico. Linha de pulso — um nó, quinas afiadas |
| 4 | `ajustes` | aba · 15 menções | A configuração. Controles deslizantes |
| 5 | `chevron` | **75 ocorrências** | Abrir, avançar, revelar. O mais usado do produto |

### Ciclo 2 — os gestos *(aprovado)*

| # | Ícone | Evidência |
|---|---|---|
| 6 | `voltar` | 41 (`&larr;` 26 + "voltar" 15) |
| 7 | `fechar` | `&times;` + todo modal |
| 8 | `ponto-estado` | 59 (`&bull;` 46 + `.dot` 13) |
| 9 | `verificado` | selo em toda tela de identidade |
| 10 | `alerta` | 17 ("aviso" 5 + "avisos" 12) |

### Ciclo 3 — os objetos *(aprovado)*

| # | Ícone | Evidência |
|---|---|---|
| 11 | `documento` | 42 ("documento" 32 + "documentos" 10) |
| 12 | `senha` | 31 |
| 13 | `aparelho` | 37 ("aparelho" 31 + "aparelhos" 6) |
| 14 | `pedido` | 35 ("pedido" 28 + "pedidos" 7) |
| 15 | `empresa` | 17 ("empresa" 10 + "empresas" 7) |

### Ciclo 4 — as ações *(aprovado)*

| # | Ícone | Evidência |
|---|---|---|
| 16 | `compartilhar` | 12 |
| 17 | `excluir` | 16 |
| 18 | `revogar` | 5 |
| 19 | `copiar` | 5 |
| 20 | `exportar` | 5 |

### Ciclo 5 — a captura *(aprovado)*

| # | Ícone | Evidência |
|---|---|---|
| 21 | `camera` | 11 ("foto") |
| 22 | `biometria` | 6 |
| 23 | `qr` | 4 |
| 24 | `buscar` | campo em toda lista |
| 25 | `filtro` | barra de filtros da Atividade |

### Ciclo 6 — a prova *(em avaliação)*

| # | Ícone | Evidência |
|---|---|---|
| 26 | `prova-selada` | 6 ("prova") — o único que pode usar a ametista |
| 27 | `escudo-cpf` | 18 ("cpf") |
| 28 | `plano` | 12 |
| 29 | `prazo` | 5 ("prazo") + "vence em" |
| 30 | `chave` | 5 |

### Ciclo 7 — os quatro que a landing pedia *(aprovado)*

Não vieram da frequência nos artboards: vieram do inventário da landing, onde
quatro conceitos não tinham equivalente entre os 30. Desenhados em 2026-09-06,
no mesmo sistema — não restaurados do conjunto anterior.

| # | Ícone | Onde | O que resolve |
|---|---|---|---|
| 31 | `balanca` | selo JURIS · card LGPD | Conformidade legal. Travessa, dois pratos em V aberto, pé |
| 32 | `raio` | card de onboarding | O instantâneo. Descarga facetada, sem uma curva |
| 33 | `mandato-teto` | card de autorizações | Autorização que sobe e **para** no teto. Trilho com abas, seta que não encosta |
| 34 | `atestacao` | card de fraude | Atestação: hexágono de blindagem com o mesmo tique do `verificado` |

---

## Como avaliar na demo

A demo mostra os 5 do ciclo atual **em cinco tamanhos** (16, 20, 24, 32, 48), nos
dois temas, e **dentro de uma linha real de tela** — porque ícone se julga no
contexto em que vive, não isolado num grid branco.

Marque **Aprovar** e o ícone sai da vitrine; o próximo da fila entra no lugar.
Marque **Refazer** e ele fica, com a sua anotação do que corrigir.

O critério que mais reprova: **legibilidade a 16px**. Se o ícone só funciona a
32px, ele não serve — a barra de abas e as linhas de lista usam 16 a 20.

---

## O vocabulário que emergiu

Três famílias de forma, nenhuma virando muleta. O equilíbrio não foi planejado
de saída — apareceu ao longo dos ciclos, e a partir do ciclo 5 virou critério:
duas vezes segurei o hexágono (`buscar`, `chave`) porque ele já estava em cinco.

| Forma | Onde | Quando usar |
|---|---|---|
| **Hexágono** | cofre, identidades, revogar, escudo-cpf, atestacao | Identidade, posse, limite. A marca |
| **Círculo** | núcleo do cofre, camera, buscar, prazo, chave | O que é contínuo ou é lente |
| **Losango** | punhos do ajustes, prova-selada, plano | O que é cristal ou camada |
| **Cunha aberta** | pratos do balanca, raio | O que se parte em ângulo — a faceta pura |

## Relações que carregam significado

Pares em que a *relação* diz o que nenhum dos dois diria sozinho:

- **`pedido` × `compartilhar`** — a caixa é idêntica; só a seta inverte. Um chega,
  o outro sai.
- **`voltar` × `chevron`** — a ponta abre a 45° exatos nos dois. Irmãos medidos,
  não parecidos.
- **`cofre` × `prova-selada`** — o hexágono é a rocha que guarda; o cristal
  lapidado é o que está guardado.
- **`verificado` × `atestacao`** — o tique é o mesmo desenho. Sozinho ele diz
  *conferido*; dentro do hexágono diz **quem garante**.
- **`compartilhar` × `mandato-teto`** — a mesma seta subindo. Numa ela escapa da
  caixa; na outra o teto a detém antes do fim.
- **`revogar` ≠ `excluir`** — revogar tira acesso, excluir apaga. Formas
  deliberadamente distintas, porque num produto de soberania de dado essa
  diferença é o produto.

## Correções feitas durante os ciclos

Registradas porque o mesmo erro tende a voltar:

| Ícone | O defeito | Como foi achado |
|---|---|---|
| `atividade` | 5 nós viravam borrão a 16px | Olhando a rampa de tamanhos |
| `cofre` | Lados de 8.30 e 10.20 — não era hexágono | Medindo depois de queixa de proporção |
| `empresa` | Larguras arbitrárias, segmento desenhado 2×, sem base | Auditoria de traço sobreposto |
| `identidades` | Estourava a área viva em 0.65 | Auditoria de limites |
| `atividade` | Único em coordenadas relativas | Auditoria (após corrigir o parser) |
| `qr` | Módulos de dados saíam a 1.7px | Régua dos 16px, antes de mostrar |
| `prova-selada` | Sem mesa: o topo em ponta lia como telhado | Queixa de proporção |
| `prova-selada` | 4 linhas convergindo no bico viravam mancha | Queixa: "não casa com o bico" |
| `prova-selada` | Aresta central estendida da mesa ao bico | Queixa: falta profundidade |
| `prova-selada` | Proporções refeitas pela referência (coroa 34%→22%) | Referência visual enviada |
| 7 ícones | Ponta redonda vazando para fora da junção | Queixa: "linhas do topo pra fora" |
| `escudo-cpf` | Ponta em cima — era hexágono em pé, não escudo | Queixa de forma estranha |
| `escudo-cpf` | Todo interior brigava com o afunilamento | 5 variantes testadas; venceu o vazio |
| `raio` | Canal interno de 1.9 fechava a 16px | Rampa de tamanhos; abriu para 3.0 encurtando os braços |
| `balanca` | Pratos em triângulo fechado viravam mancha | Rampa; viraram V aberto, com a travessa fazendo o topo |
| `balanca` | Travessa e pratos formavam um telhado, não uma balança | A travessa passou a sobrar dos pratos |
| `mandato-teto` | Variante de colchetes com losango lia como *enquadrar* | A/B contra a seta no teto; a seta venceu |


---

## Duas lições que valem para os próximos

**Contar linhas não basta; o que conta é o ângulo entre elas.** No bico do
`prova-selada`, quatro linhas assimétricas viravam mancha; três simétricas
separadas por 39.1° leem como sólido. A régua de "≤7 nós" não pega isso — só
olhar pega.

**Levar a palavra ao pé da letra pode custar o desenho inteiro.** No
`prova-selada`, ao ouvir "não está com aspecto de prisma 3D" refiz a peça como
coluna hexagonal em perspectiva. Geometricamente estava certo — projeção frontal
de fato não mostra volume — e mesmo assim era a resposta errada: a palavra era
"prisma", mas o objeto pedido era **diamante**. Revertido.

A lição não é de geometria: quando uma queixa de aparência chega com um termo
técnico, confirme o OBJETO antes de trocar a construção. Ajustar o desenho
errado com rigor continua sendo ajustar o desenho errado.

**Espaço interno tem que ser medido contra a parede que afunila.** No
`escudo-cpf`, todo interior testado brigava com a diagonal abaixo de `y=11.6`.
A saída foi não ter interior: **marca nenhuma sobrevive a 16px melhor que
qualquer marca**, e o rótulo ao lado já diz o que o ícone significa.
