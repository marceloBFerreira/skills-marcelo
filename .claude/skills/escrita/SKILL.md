---
name: escrita
description: Como escrever um texto que outra pessoa vai ler, sem cara de IA - documento, relatório, proposta, post-mortem, mensagem de aplicativo, ensaio, texto de estudo. Use em "escreve um documento sobre...", "revisa esse texto", "monta a mensagem para o grupo", "faz o Word", "resume a reunião", em qualquer língua. Peça jurídica ou repositório com skill de redação própria - use a dele.
---

# Escrita

Estas regras valem para texto que uma pessoa assina e outra lê. Elas não valem para a conversa do Claude com quem
pediu. Valem igual em português e em inglês; só muda a língua.

O objetivo é o texto soar como uma pessoa com opinião, escrito por alguém do time. Texto com cara de IA perde o
leitor.

## Passos

1. Descubra o tipo de texto e leia o arquivo dele:
   - documento científico, documento de negócio ou relatório em HTML: [documentos.md](documentos.md)
   - mensagem em aplicativo de conversa ou post para um grupo: [mensagens.md](mensagens.md)
   - ensaio, curso ou texto de estudo: [ensaios.md](ensaios.md)
   - aparência do documento (fonte, tamanho, cabeçalho, Word, Google Docs): [formatacao.md](formatacao.md)
2. Se houver textos de quem vai ler (o canal, a conversa, documentos antigos do time), leia antes e copie o nível
   de linguagem, o tamanho e o tom.
3. Escreva o rascunho em um arquivo `.md`.
4. Rode o verificador e corrija o que ele apontar:
   `uv run "${CLAUDE_SKILL_DIR}/scripts/check.py" caminho/do/rascunho.md`
   Ele aponta suspeitas. Avalie cada uma: algumas são falso alarme. Ele não pega trios nem listas simétricas; esses você confere lendo.
5. Mostre o rascunho a quem pediu antes de enviar, publicar ou editar um documento.

## Todo texto

- A primeira frase é a conclusão e, quando há decisão, o que fazer.
- O texto diz o que fazer, como sabemos ("comparando os mesmos 4 meses") e assume a dúvida uma vez, onde ela
  existe.
- Palavras comuns, as que o time usa. Escreva com sujeito ("nós", "a gente" em mensagem). Ligue as frases
  ("porém", "por causa de", "mas", "já que"). Para incerteza, palavras simples ("pode", "provavelmente", "talvez",
  "acreditamos").
- No máximo 2 números por frase e um parêntese por parágrafo. Um par antes → depois conta como um. Só número
  medido.
- Compare com casos que o leitor conhece, pelo nome.
- Defina só o que o leitor não conhece. Explique tudo o que foi inventado no trabalho (uma métrica, um corte, um
  limite), e diga quando um valor é convenção.
- Uma limitação, a maior, dita uma vez, com o motivo e se ela mudaria a conclusão.
- Ritmo desigual: parágrafos e seções de tamanhos diferentes, sem molde repetido item por item.
- Termine com o próximo passo concreto ou com a última informação. O texto não termina com pergunta ("faz
  sentido?", "o que acham?"). Quando precisar de uma decisão, peça direto à pessoa ("Fulano, preciso do ok até
  sexta").
- O que a pessoa cortou de um rascunho não volta no seguinte, nem com outras palavras. Se parecer necessário,
  pergunte.
- Um comentário dela aponta um problema e não limita o conserto. Mude o que deixar o trecho melhor, inclusive o texto
  em volta.
- Antes de mudar um documento ou apresentação compartilhados, liste cada mudança, numerada por seção ou slide, e
  aplique só as aprovadas.

## O que não escrever

A IA repete estes vícios mesmo depois de avisada. Confira um por um.

- "X, não Y" em qualquer forma: "não é X, é Y", "não X, mas Y", "não se trata de X", "o custo está em A, não em B".
- Frase curta abrindo o parágrafo ("A resposta é não.", "Começando pelos novos."). O parágrafo abre com a frase
  que carrega o conteúdo. É o sinal mais forte de texto de IA.
- Trios arrumadinhos e listas simétricas.
- Travessão (—). Use vírgula, ponto, parênteses ou " - ".
- Linha que abre com rótulo em negrito ("**Referência:** ..."). Um rótulo simples como "Objetivo:" ou "Obs:" pode
  aparecer de vez em quando.
- Numeração dentro do parágrafo "(1), (2), (3)". Dois motivos são duas frases.
- Frase de moral ou de efeito: "o ponto é", "em resumo", "a lição é", "Takeaways", "Key insight".
- "TL;DR" com tópicos; "Pergunta / Resposta / Dados"; "Como foi calculado:".
- Abertura genérica ("Este documento tem como objetivo...").
- Gentileza de máquina ("Espero que ajude", "Ótima pergunta").
- Defesa contra objeção que ninguém fez.
- Frase dramática ou absoluta.

## Palavras

- Absolutos: "todo", "sempre", "nunca", "inteiro", "pelo menos" ("every", "never", "whole", "at least"). Corte, a
  menos que seja literalmente verdade.
- Verbos de metáfora para números: "o número fica em", "chega a", "os dados mostram" ("reads", "sits at", "lands
  at", "comes in at", "the data shows"). Diga "é", "foi", "vemos".
- A IA liga tudo com "então" e "assim" ("so", "then"). Pessoas usam "porém", "mas", "por causa de" ("however",
  "but", "due to").
- Palavras a cortar: genuinamente, honestamente, verdadeiramente, crucialmente, "vale notar", "vale ressaltar"
  (genuinely, honestly, truly, squarely, starkly, decisively, comfortably, mechanically, delve, pivotal, seamless,
  underscore, nuanced, striking, "it is worth noting").
- Palavras de escritório, no máximo uma vez por documento: chave, crucial, robusto, significativo, cenário,
  alavancar, destravar, claramente, de fato (key, crucial, robust, meaningful, landscape, leverage, unlock,
  clearly, in fact).

## Tabelas

- Tabela só quando ela guarda mais de uns 6 números, e sempre com a frase que diz o que ela mostra.
- Tabela de apoio vai em seção recolhida ou no apêndice, e o texto aponta para ela pelo nome.
