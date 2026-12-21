# Instalar no computador (instruções para o Claude)

Objetivo: fazer o `CLAUDE.md` e as skills deste repositório valerem em todos os projetos da pessoa, sem apagar nada que
ela já tenha.

1. **Pergunte o que ela quer:** tudo, só as skills, ou algumas. O `CLAUDE.md` traz preferências pessoais do autor;
   ofereça ler junto e adaptar.
2. **Olhe o que já existe** em `~/.claude/CLAUDE.md` e `~/.claude/skills/`. Mostre em poucas linhas o que muda e espere
   o "sim".
3. **Skills.** Para cada uma escolhida, sem substituir pasta de mesmo nome:
   - Mac e Linux: `ln -s "<repositório>/.claude/skills/<nome>" ~/.claude/skills/<nome>`. Com o link, um `git pull`
     atualiza tudo.
   - Windows: copie a pasta. Para atualizar, copie de novo.
4. **`CLAUDE.md`.** Se a pessoa não tem um, copie este para `~/.claude/CLAUDE.md`. Se tem, proponha a junção, regra por
   regra. Depois da cópia o arquivo é dela.
5. **Confira:** `uv run .claude/skills/montar-repositorio/scripts/conferir_descricoes.py ~/.claude/skills` precisa
   terminar com "OK". Sem o `uv`, as skills funcionam e só os verificadores param; ofereça instalar.
6. Peça que ela abra uma conversa nova em outra pasta e faça um pedido comum, como "escreve uma mensagem para o time
   sobre X", para ver a skill abrir.
