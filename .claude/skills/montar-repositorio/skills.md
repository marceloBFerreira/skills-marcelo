# Escrever uma skill

## Passos

1. **Procure uma parecida.** Prefira ajustar a que existe a criar outra.
2. **Entenda a tarefa:** o que a dispara, o que ela precisa, o resultado esperado. Se ela acabou de ser feita na
   conversa, extraia os passos que funcionaram.
3. **Escreva o `SKILL.md`** e mostre o rascunho à pessoa antes de gravar.
4. **Confira as descrições:** `uv run "${CLAUDE_SKILL_DIR}/scripts/conferir_descricoes.py" <pasta de skills>`.
   Só entregue com "OK".
5. **Veja se dispara:** em uma conversa nova, faça o pedido com palavras diferentes das que estão na descrição.

## A descrição

É só por ela que o Claude decide abrir a skill. **No máximo 380 caracteres**, nesta ordem:

1. o que a skill faz, em uma frase;
2. de 3 a 6 pedidos reais, com as palavras que a pessoa usa;
3. com qual outra skill não confundir.

O passo a passo fica no corpo. Quando a descrição resume o processo, o Claude pode seguir o resumo e não ler o resto.

**Por que 380.** A lista com todas as descrições divide um espaço fixo no contexto (1% dele, segundo a
[documentação](https://code.claude.com/docs/en/skills)). Quando ela não cabe, o Claude Code corta descrições sem avisar
na conversa. Em um repositório com 31 skills, com descrições de cerca de 800 caracteres, 26 das 30 listadas chegaram
cortadas perto de 400, e várias perderam o "não confundir", que ficava no fim. O limite oficial por descrição (1.024)
não protege disso, porque o espaço é dividido entre todas. Frase nova entra no lugar de outra.

## O corpo

- Menos de 500 linhas. A maioria cabe em 100.
- Só o que o Claude não sabe: a sua regra, o seu caminho, o seu formato. Passos numerados e curtos.
- Detalhe que só parte dos pedidos usa vai para outro arquivo da pasta, com link direto do `SKILL.md`. Um nível só.
- Passo que precisa sair igual toda vez vira script. Diga se é para rodar ou para ler.
- Um exemplo bom ensina mais que cinco regras.
- Um padrão recomendado, com a saída para a exceção, em vez de uma lista de opções.
