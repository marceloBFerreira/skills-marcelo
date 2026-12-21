---
name: graficos
description: Padrão visual de gráficos e dashboards - cores, título, legenda, o cartão em volta do gráfico e a organização do painel, em qualquer biblioteca (matplotlib, plotly, HTML). Use antes de criar ou ajustar um gráfico - "faz um gráfico de...", "plota isso", "monta um dashboard", "melhora esse gráfico", relatório com gráficos. O que medir e como comparar - analises.
---

# Gráficos e dashboards

Estas regras ganham de qualquer padrão genérico de visualização. O texto em volta dos gráficos segue a skill
`escrita`.

## Em volta do gráfico

- Cada gráfico tem um título que diz o que ele mostra, e uma ou duas frases simples com números medidos (no
  máximo 2 números por frase).
- Cartão em volta do gráfico:
  - título: o achado, escrito como frase;
  - subtítulo: o recorte dos dados (o quê, onde, quando), sem lista de números;
  - o gráfico;
  - rodapé: como ler, em uma frase simples.

## Dentro do gráfico

- Título "Métrica (Y) versus Dimensão (X)". Subtítulo "por Dimensão (Cores)" quando há cores.
- Legenda embaixo do gráfico: o recorte dos dados e notas numeradas, uma para cada decisão de análise.
- Cores, nesta ordem: `#0C66B5`, `#BA1D32`, `#0F8E40`, `#E56F20`.
- Barras com preenchimento de opacidade 0,2 e borda de 1,6 na cor da série.
- Barras de erro na cor da série, com as pontas.
- Só linhas de grade horizontais, em `#e5e5e5`. Legenda das séries embaixo. Sem rótulo de valor nos pontos, a
  menos que a pessoa peça.
- Fonte DejaVu Sans ou Helvetica. Texto em `#1a1a1a`; texto secundário em `#5c5c5c`.
- Gráfico que vai para Word ou Google Docs: poucas barras, grossas e próximas; cor por grupo quando ajudar.

## Dashboards

- Modo escuro por padrão, com botão para o modo claro.
- Os gráficos dominam a tela. Todo bloco que não é gráfico (data dos dados, tabelas de referência, definições,
  seletores) fica em seção recolhida.
- Com muitos painéis, um botão de mostrar/esconder por métrica.
- O HTML gerado é aberto no navegador na hora, pelo próprio script.
