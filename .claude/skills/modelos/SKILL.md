---
name: modelos
description: Como propor, montar e defender um modelo de data science, estatística ou machine learning que sai de um princípio, com poucos parâmetros e incerteza honesta. Use em "faz um modelo para...", "como prever isso?", "melhora esse modelo", "que método usar?", "calibra isso", ou ao mudar um modelo existente. Só medir ou comparar números, sem modelo - analises.
---

# Modelos

O modelo precisa ser defendido diante de outras pessoas. Por isso ele sai de um princípio, e quem lê entende de onde
veio cada parte.

## Passos

1. **Conceito.** Antes do código, escreva em poucas frases o que se sabe, o que é incerto e de onde vem a informação.
2. **Derivação.** Derive o modelo desse conceito. Procure o mais simples: matemática elegante, fácil de explicar.
3. **Proposta.** Mostre à pessoa um ou dois modelos, cada um explicado do zero, com a recomendação. Só então teste.
4. **Base.** Diga quais casos estão nela e quantas observações cada um tem. "O caso típico" não serve. Caso pequeno ou
   estranho é mostrado, e não entra em silêncio.
5. **Teste.** Escolha os horizontes antes de ver o resultado e mantenha-os fixos. Reporte erro e viés juntos em cada um.
6. **Resultado.** Diga o que melhorou, onde o modelo falha e por que o resultado faz sentido.

## Regras

- Cada número do modelo tem um motivo que cabe em uma frase. Sem multiplicador, limite ou janela ajustados na mão.
- Um modelo só para todos os casos. Sem chave por caso, sem "método A aqui e método B ali", sem média de dois métodos
  porque pontuou melhor.
- Não rode muitas variantes para escolher a vencedora: o melhor de muitas tentativas é otimista.
- A incerteza entra pela estatística: tamanho da amostra no ruído, quantidade de dados na verossimilhança, prior
  aprendido de casos comparáveis.
- Resultado ruim leva de volta ao conceito (que informação falta?), e não a um remendo no caso que falhou.

## Exemplo

Taxa de uma unidade nova, com 12 observações, quando as antigas têm milhares.

- **Remendo:** "se tiver menos de 30 observações, use a média geral". Por que 30? E com 31 a estimativa dá um salto.
- **Princípio:** a taxa de cada unidade vem de uma distribuição comum, aprendida das outras unidades. Com poucos dados
  a estimativa fica perto dessa distribuição, e se afasta conforme chegam observações. Um modelo só, sem limite
  escolhido na mão, e a faixa de incerteza sai junto.
