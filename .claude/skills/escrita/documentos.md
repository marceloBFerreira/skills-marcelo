# Documentos

Leia junto com as regras de `SKILL.md`. A aparência (fonte, tamanho, cabeçalho) está em `formatacao.md`.

## Registro

- "Nós" para o trabalho e para a opinião do time ("Propomos", "sugerimos", "Acreditamos que…"). "Eu" não aparece.
- Nada de conversa. O que foi medido é dito como fato.
- Aproximação escrita como "~R$ 369 mil" ou "cerca de R$ 369 mil". "Tipo" e "um monte de" não entram.
- Quando um teste com dados passados mostra a direção de um erro, diga a direção como fato ("o modelo subestima
  a demanda"), e não "acho que está um pouco baixo".
- Resumo do documento de outra pessoa não ganha recomendação que não estava nele.

## Documento científico

Para método, modelo, derivação ou calibração.

- Resumo com a pergunta, o veredito e o que muda na prática. Ele precisa fazer sentido sozinho.
- Motivação curta, quando precisar. Premissas com nome antes dos números. Na derivação, uma ideia por parágrafo.
- Um exemplo pequeno, com números, logo depois de cada ideia nova.
- Resultados na ordem da confiança que temos neles. A maior limitação, uma vez.
- "Apêndice 1: …", "Apêndice 2: …" para derivações longas, checagens e tabelas. Cada checagem é explicada em
  prosa (o que ela avalia e o que deu); tabela de passou/não passou não serve.

## Documento de negócio

Para decisão, post-mortem, proposta de teste, custo de uma mudança, texto para a diretoria ou para um gestor.

- Primeira frase: o que fazer e o que isso custa ou rende. Depois, um Resumo de 2 a 4 frases em prosa.
- Em post-mortem com vários casos, a causa provável de cada um, em linhas de tamanhos diferentes.
- O corpo não abre com método nem premissas. Eles vão para o apêndice, escrito como documento científico. No
  corpo, o método entra como um trecho da frase ("comparando os mesmos 4 meses, ...").
- 1 a 2 páginas de prosa ligada. Achados separados de sugestões ("sugerimos").
- Recomendação é ação concreta ("reduzir de 14 para cerca de 3 dias como primeiro teste; rodar de 2 a 4
  semanas").
- Proposta de teste: o que vamos fazer, o que isso testa, a regra de decisão escrita antes do teste ("se o
  indicador subir 2 pontos em 14 dias, seguimos; se não, voltamos ao valor anterior"), o custo, e o melhor
  argumento contrário antes da proposta.
- Texto para a diretoria: dois ou três parágrafos ligados, sem rótulos, sem itálico, sem negrito, sem tabela
  pequena.

## Relatório em HTML

Muitos gráficos, poucas palavras. Os gráficos seguem a skill `graficos`.

- Abre com um Resumo em prosa, como um documento. Sem "Seção 1", sem resumo de uma linha embaixo de cada título
  repetindo o parágrafo.
- Cada seção: uma ou duas frases com o achado, o gráfico, uma frase de leitura. Os números detalhados ficam no
  gráfico e na dica que aparece ao passar o mouse.
- Método em um parágrafo de prosa. Linhas soltas como "Janela de teste: ..." não servem.
- Escreva todo o texto em um `.md` primeiro e mostre a quem pediu. O HTML vem depois.
