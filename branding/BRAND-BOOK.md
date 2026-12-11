# Basalt ID — Manual de Identidade Visual & Brand Book (Alternativa 01)

> **"A rocha matriz da identidade soberana. Inexpugnável como o leito basáltico da Terra, precisa como a geometria hexagonal da natureza."**

---

## 1. Filosofia & Narrativa da Marca

### O Problema do "Vidro Fino"
Os birôs de crédito e cadastros centralizados tradicionais armazenam dados em "vidro fino" — estruturas frágeis, centralizadas e permeáveis, onde um único vazamento expõe fotos de documentos, filiação e CPFs de centenas de milhões de cidadãos na deep web.

### A Solução Basalt ID
A **Basalt ID** estabelece um novo paradigma geológico e criptográfico:
- A identidade é ancorada no **leito rochoso (*bedrock*) do hardware do próprio usuário**.
- Objetivo do desenho: nenhum dado bruto transmitido ou guardado por terceiros.
- Objetivo do desenho: apenas atestados matemáticos de Conhecimento Zero (*Zero-Knowledge Proofs*)
  trafegando na rede. A construção da camada de prova ainda é decisão em aberto
  (`arquitetura/02-camada-de-prova-criptografica.md`), e nada disso está implementado.
- **Regra de comunicação:** enquanto for objetivo, escrever como objetivo. Alegação de
  privacidade que a arquitetura ainda não entrega vira propaganda enganosa sob o CDC,
  art. 37, e o ônus de provar a veracidade é de quem veicula (art. 38).

---

## 2. Referências Minerais Reais

> **Atualizado em 2026-09-04 — paleta Geodo Completo.** A versão anterior desta
> seção tirava cor de um único mineral (olivina), e o resultado era uma
> identidade com uma só voz cromática: rasa para sustentar um sistema. A paleta
> em vigor sai da **sequência de cristalização de um geodo da Formação Serra
> Geral**. Guia de uso em [`PALETA.md`](PALETA.md); estudo completo das dez
> direções avaliadas em
> [`references/paleta-cores/ESTUDO-2026-09-04-dez-basaltos.md`](references/paleta-cores/ESTUDO-2026-09-04-dez-basaltos.md).

A identidade visual de Basalt ID não utiliza neons de ficção científica nem clichês de inteligência artificial. Suas cores são extraídas da geologia do basalto vulcânico brasileiro — a Formação Serra Geral, o maior derrame basáltico continental do mundo, que é a rocha debaixo do Sul e do Sudeste.

Os geodos de Ametista do Sul (RS) cristalizam numa **sequência física, de fora para dentro**. É ela que organiza a paleta, e é a mesma estrutura do produto: camadas de rocha protegendo o mais precioso no centro.

```
basalto        borda de           bandas de        quartzo      ametista     calcita
hospedeiro  →  celadonita      →  ágata /       →  incolor  →   violeta   →  tardia
               verde-escura       calcedônia                                 no centro
```

Os fluidos que abriram esses geodos vieram do **Aquífero Guarani**, saturados de sílica.

**As sete vozes, e o cargo de cada uma:**

1. **Basalto (`#0B0F12`):** O corpo denso e opaco da rocha. A matriz — fundo, superfície e borda. Nunca é conteúdo.
2. **Celadonita (`#4C7A66`):** A borda verde-escura que, no geodo, separa a rocha do cristal. O limite: contorno de selo, de cápsula, de prova. Nunca preenche.
3. **Olivina (`#7CB58D` preenchimento, `#9ACBA8` texto):** Silicato de magnésio e ferro que se cristaliza dentro do magma em verde-oliva translúcido. **A marca** — ação, confirmação, o que a pessoa pode tocar.
4. **Ágata (`#5B84A6`, `#8496A3`, `#C2A277`, `#D8D2C4`):** As bandas concêntricas do geodo. Os dados: séries de gráfico, ilustração, e o aviso.
5. **Ametista (`#A594C9`):** O centro do geodo. **O precioso, e é escasso por regra** — só prova criptográfica selada e identidade atestada. Se aparecer duas vezes na mesma tela, está errado.
6. **Hematita (`#A84232` borda, `#D98771` texto):** As linhas de oxidação do ferro em contato com oxigênio e água. A oxidação: erro, risco, ação destrutiva. Substitui o vermelho genérico de formulário por uma terracota vulcânica.
7. **Sílica e Calcita (`#F4F2EC`):** A cinza vulcânica purificada, um branco com substância e textura de papel nobre. O papel: texto no escuro, fundo no claro.

**Uma regra estrutural, não estilística:** o botão primário é **fundo de olivina clara com tinta de basalto** (8.11:1). A construção inversa — fundo escuro com texto sílica — dava 3.71:1 e reprovava em WCAG AA. Todo par texto/fundo da paleta passa em AA nos dois temas, verificado por `verificar-tokens.py`.

**Diferenciação:** verde é o espaço aberto no setor de identidade brasileiro — gov.br é azul-liderado e a Serasa Experian (dona do Serasa Pass, concorrente direto) ocupa azul, magenta e roxo. A ametista é a única cor da paleta vizinha de território de concorrente, e é a escassez de uso que a mantém distinta.

---

## 3. Geometria do Símbolo da Logo

> **Reescrita em 2026-09-06 — fase 13, o penedo geodo.** A versão anterior desta
> seção descrevia *prisma hexagonal externo*, *arcos biométricos concêntricos*
> e *núcleo de cristal de olivina* — uma marca que não existe desde a fase 01
> das 12 fases de exploração (ver
> [`DOCUMENTACAO-ESCOLHA-LOGOTIPO.md`](DOCUMENTACAO-ESCOLHA-LOGOTIPO.md)). O
> símbolo real sempre foi um penedo irregular escarpado, nunca um hexágono
> com arcos internos. Guia de uso completo, com os dois níveis e os três
> temas, em [`MARCA.md`](MARCA.md).

O símbolo é um penedo de basalto — uma escarpa de cume único e apontado, não um
prisma de topo achatado com anéis internos:

```
        ▲            Cume apontado — um vértice só. A escarpa sobe e quebra
       ╱│╲           em facetas, não em anéis concêntricos
      ╱ │ ╲
     ╱  │  ╲          As facetas do ombro e do cume são tons da MESMA
    ╱───┼───╲         família mineral (basalto) — a luz muda de faceta
   ╱     ╲    ╲        para faceta, o mineral não
  ╱       ╲ ▓▓▓╲
 ╱_________╲▓▓▓▓╲     A faceta de sombra, à direita, carrega o único
 ╲___________════╱    degradê do símbolo: cinza mineral → verde metálico
 ══════════════════   máfico → carvão — a "sutileza mineral 4%" fechada
════════════════════  na fase 12, antes da geometria mudar na fase 13

                       Alicerce de dois degraus chanfrados, assentando
                       o penedo — herança inegociável das 12 fases
```

- **A escarpa de cume apontado.** Um único vértice no topo, não um prisma de
  seis lados visto de frente. A silhueta fecha por completo sobre as facetas —
  nenhum trecho do contorno mostra o fundo por baixo (0% de área exposta,
  contra 15,8% na variação anterior consagrada, o Met-11 — ver
  [`DOCUMENTACAO-ESCOLHA-LOGOTIPO.md`](DOCUMENTACAO-ESCOLHA-LOGOTIPO.md)).
- **As facetas em tons da mesma família mineral.** Cada faceta do ombro e do
  cume é um tom de basalto diferente — mais claro onde a luz bate, mais escuro
  onde não bate — mas a família nunca muda. É a mesma regra que rege a paleta
  inteira: cor não decora, tem cargo (ver [`PALETA.md`](PALETA.md)).
- **A faceta de sombra em degradê.** Só ela carrega gradiente: cinza mineral
  → verde metálico máfico → carvão. É a mesma "sutileza mineral 4%" fechada na
  fase 12 — a presença tecnológica discreta, nunca um adesivo verde por cima
  da pedra.
- **O alicerce de dois degraus.** A base escalonada é a única peça que
  atravessou as 12 fases de exploração intacta — o centro de gravidade
  fiduciário que a marca teve desde a primeira decisão. Cada degrau é
  chanfrado a **59,3°** da horizontal (`dx 2,5`, `dy 4,2` → `atan(4,2/2,5)`).
  **Não é 45°.** A documentação afirmou "chanfrado a 45°" desde a fase 01, e a
  afirmação sempre foi falsa — a geometria nunca mudou, foi medida agora pela
  primeira vez. Não "corrija" de volta para 45°.
- **Massa assentada, não pendente.** O centroide da massa do penedo fica a
  1,20% do centro óptico do alicerce — dentro do teto de 2% que o próprio
  desenho se impõe. É o defeito que a variação anterior tinha (a pedra pendia
  para a direita sobre uma base centrada) e que a fase 13 fechou.

O desenho existe em dois níveis — pleno a partir de 64px, reduzido de 16 a
32px, cada um com seu próprio orçamento de nós e de degraus — e em três temas,
todos derivados de `tokens.css`. Nenhuma cor do símbolo é cravada fora da
paleta. Detalhes de cada nível, do respiro e dos usos proibidos em
[`MARCA.md`](MARCA.md).

---

## 4. Família de Produtos

1. **Basalt ID:** A camada de protocolo e soberania cadastral.
2. **Basalt Vault:** O cofre local de chaves no Secure Enclave do smartphone.
3. **BasaltPass:** O botão e credencial de autorização instantânea em 1 toque.
4. **Basalt Core / API:** A infraestrutura para desenvolvedores e empresas.

---

## 5. Arquitetura da Interface em 3 Abas Estratégicas

Para evitar sobrecarga cognitiva, a experiência de produto e da landing page é segmentada em 3 missões claras:

- **01. Visão Geral (Página Principal):** Focada exclusivamente em conversão e valor para o cidadão (**Para Você**) e para a empresa (**Para Empresas**).
- **02. Cripto & Dev Hub:** Reúne tudo o que é técnico no mesmo ambiente: o simulador interativo ZK, a documentação de predicados e o terminal de código com simulação de API ao vivo.
- **03. Conformidade LGPD & FAQ:** Análise jurídica do Art. 6º, III da Lei 13.709/2018 (Minimização), tabela de mitigação de risco e perguntas frequentes.
