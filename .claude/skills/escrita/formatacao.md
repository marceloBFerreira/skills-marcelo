# Aparência do documento

Vale só para a aparência. O jeito de escrever está em `SKILL.md` e `documentos.md`.

A parte "No Word" e a parte de código ainda não foram testadas em um documento de verdade. Confira o resultado na
primeira vez que usar e corrija este arquivo.

## Regras (qualquer ferramenta)

Página com fundo branco. Documento contínuo, sem quebra de página, quando a ferramenta permitir.

| Elemento | Fonte | Tamanho | Estilo | Alinhamento |
|---|---|---|---|---|
| Texto normal | Roboto Light | 11 | preto | justificado |
| Título do documento | Roboto Medium | 14 | preto | centralizado |
| Autor e data | Roboto Light | 8 | cinza #666666 | centralizado |
| Título de seção, nível 1 | Roboto | 11 | negrito | à esquerda |
| Título de seção, nível 2 | Roboto Medium | 11 | normal | à esquerda |
| Título de seção, nível 3 | Roboto | 11 | itálico | à esquerda |

- Espaçamento entre linhas: 1,15.
- Sem espaço antes ou depois do parágrafo. A separação é uma linha em branco entre parágrafos e antes e depois de
  cada título de seção.
- Os títulos de seção têm o mesmo tamanho do texto. O que muda é o peso (negrito, médio) ou o itálico.

Cabeçalho do documento:

1. Título, centralizado.
2. Autor, na linha de baixo.
3. Data, na linha seguinte, no formato AAAA-MM-DD.
4. Duas linhas em branco.
5. Primeira seção: "Resumo" ("Summary" em documento em inglês).

Dentro do texto:

- Ênfase: negrito, ou Roboto normal no meio do texto em Light.
- Nota lateral em itálico, começando com "Obs:".
- Links: azul #1155CC, sublinhado.
- Listas: marcadores ou numeração padrão da ferramenta, recuo de 36 pt (1,27 cm), mesmo texto do corpo.
- Fórmulas e imagens de fórmula: centralizadas, em parágrafo próprio.
- Gráficos: em parágrafo próprio, com uma linha em branco antes e depois. A frase que explica o gráfico vem antes
  dele.

## No Word

- A Roboto não vem com o Windows nem com o Office. Instalada, ela aparece como três famílias: "Roboto", "Roboto
  Light" e "Roboto Medium". Quem abrir sem a fonte vê outra no lugar. A troca mais próxima com fontes do Windows é
  Segoe UI Light (corpo), Segoe UI Semibold (título e nível 2) e Segoe UI (níveis 1 e 3). Para mandar para fora,
  exporte em PDF.
- Use os estilos Título, Subtítulo (autor e data), Normal e Título 1 a 3. Formate um parágrafo de cada tipo e, no
  estilo, botão direito → "Atualizar para corresponder à seleção".
- Parágrafo: espaçamento entre linhas "Múltiplos" 1,15; Antes 0 pt; Depois 0 pt. O Word vem com "Depois 8 pt" no
  Normal e espaço antes nos títulos; zere nos estilos.
- O Word pinta os títulos de azul. Troque para preto.
- O Word não tem documento sem páginas. Use A4, margens normais, sem quebra de página forçada.
- Autor e data como texto simples.
- Troque a cor do estilo Hyperlink para #1155CC.
- Para reaproveitar, salve um documento vazio com esses estilos como modelo (.dotx).

## Nova versão de um Word que já existe

- Nunca grave por cima. Entregue dois arquivos: a versão limpa e a versão com marcas de revisão contra a anterior, com
  comentários só nas mudanças de substância.
- Comentário de outra pessoa fica como está, nas duas.

## No Google Docs

- Sem páginas: Arquivo → Configuração da página → Sem páginas.
- Autor e data podem ser os blocos inteligentes: digite @ e o nome, @ e a data.
- Formate um parágrafo de cada tipo e use Formatar → Estilos de parágrafo → "Atualizar 'X' para corresponder".

## Gerando o .docx por código (python-docx)

- Edite os estilos nomeados (`document.styles['Normal']`, `'Title'`, `'Subtitle'`, `'Heading 1'` a
  `'Heading 3'`): `font.name`, `font.size`, `font.bold`, `font.italic`, `font.color.rgb`, e em `paragraph_format`:
  `alignment`, `line_spacing = 1.15`, `space_before = Pt(0)`, `space_after = Pt(0)`.
- O peso da fonte vai no nome da família ("Roboto Light", "Roboto Medium").
- Cores: cinza `RGBColor(0x66, 0x66, 0x66)`; azul do link `RGBColor(0x11, 0x55, 0xCC)`.
