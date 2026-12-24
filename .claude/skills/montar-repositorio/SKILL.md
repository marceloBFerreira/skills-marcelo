---
name: montar-repositorio
description: Como criar e manter um repositório que o Claude entende e que aprende com o uso - CLAUDE.md curto, skills, SETUP e cada regra num lugar só. Use em "cria um repositório", "organiza esse repo", "escreve o CLAUDE.md", "cria uma skill", "transforma isso numa skill", "faça sempre assim", "a skill X não disparou" ou "revisa as skills".
---

# Montar e manter um repositório

A meta é um repositório simples, que uma pessoa nova abre e usa conversando. Ele começa quase vazio e cresce pelo uso:
estrutura criada antes da necessidade vira bagunça.

## O que vai em cada lugar

| Lugar | O que guarda |
|---|---|
| `README.md` | para pessoas: para que serve, como começar |
| `CLAUDE.md` | para o Claude, lido em toda conversa: quem usa, regras que não mudam, onde está cada coisa |
| `SETUP.md` | passo a passo que o Claude segue para preparar um computador novo |
| `.claude/skills/<nome>/` | **como fazer** uma tarefa que se repete |
| `conhecimento/` | **o que se sabe**: decisões, lições, padrões |
| `scripts/` | passos que precisam dar sempre o mesmo resultado |

Preferência de uma pessoa só (tom, formato de resposta) fica no `~/.claude/CLAUDE.md` dela, fora do repositório do time.

## Regras

- **Cada regra num lugar só.** Os outros arquivos apontam para ela em uma linha. Regra copiada diverge.
- **`CLAUDE.md` curto:** menos de 200 linhas, sem linhas gigantes. Entra o que vale em quase toda conversa e o Claude
  não descobre lendo os arquivos. Detalhe de uma tarefa vai para a skill dela.
- **Poucas regras fortes**, com o motivo quando ele não é óbvio. Exceção que se repete vira regra objetiva.
- **Instrução em texto antes de automação.** Hook é código escondido: quebra quando um caminho muda, e quem corrige um
  comportamento pode nem lembrar que ele existe. Só vale em dois casos: pedir confirmação antes do que não tem volta
  (apagar, sobrescrever um original, publicar em produção), ou tarefa mecânica de toda sessão, como baixar o que os
  colegas enviaram. Se houver um, o `CLAUDE.md` diz que ele existe.
- **Uma fonte única** para cada dado (caminho, tabela, configuração). Caminho que muda por computador fica num arquivo
  de configuração local, fora do Git.
- **Fora do Git:** senhas, chaves, dados pessoais e arquivos grandes. Antes de tornar um repositório público, procure
  nomes de empresas, pessoas e clientes nos arquivos e no histórico, e confira o e-mail dos commits.

## Vários repositórios

- **Um repositório-mãe.** A pessoa clona só ele e abre o Claude por ele. Lá ficam as skills comuns e uma lista: o que é cada
  repositório, quem cuida e quando usar.
- **Os outros entram sob demanda**, em `repos/`, que o Git da mãe ignora. O Claude clona só os que a tarefa pede e lê as
  regras de cada um antes de mexer nele.
- **Sem plugin para instalar.** As skills moram na pasta e se atualizam com o `git pull` do começo da sessão.
- **Leia da fonte.** O que outro repositório já sabe é lido lá, e não copiado para cá.
- **Eles andam juntos.** Mudança em um que afeta outro só termina quando os dois estão certos. A lista do que atualizar fica
  na mãe.

## Como o repositório aprende

1. Pedido sem skill, skill que falhou ou contorno que deu certo: anote uma linha em um registro (`registro/USOS_NOVOS.md`),
   só com o "como", sem dados do caso.
2. Aconteceu uma vez, fica no registro. Repetiu, vira skill ou ajuste em uma que já existe.
3. De tempos em tempos, releia o registro: junte skills parecidas, apague o que ninguém usa, resolva conflitos.
4. Skill nova de uma pessoa entra marcada como `experimental` no texto até o dono do repositório aprovar. Procedimento
   que só uma pessoa usa leva o nome dela no começo.

## Criar ou ajustar uma skill

Leia [skills.md](skills.md), que traz o limite da descrição e a conferência obrigatória.
