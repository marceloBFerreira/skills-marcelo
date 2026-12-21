"""Verificador de rascunhos da skill `escrita`.

Uso: uv run check.py rascunho.md [outro.md ...]

Aponta trechos que costumam denunciar texto de IA, segundo as regras de SKILL.md.
São suspeitas: cada uma precisa ser lida por alguém. Não pega trios nem listas simétricas.
Sai com código 1 quando encontra algo.
"""

import re
import sys

MAX_NUMEROS_POR_FRASE = 2
MAX_PARENTESES_POR_PARAGRAFO = 1
MIN_PALAVRAS_NA_ABERTURA = 10

# (regra, expressão). Todas sem diferenciar maiúsculas.
PADROES = [
    ("travessão", r"—"),
    ("'X, não Y'", r"\bnão (é|são|foi|era|se trata)\b[^.;:?!]{0,80}[,;]\s*(é|são|foi|mas|e sim)\b"),
    ("'X, não Y'", r"\bnão se trata de\b"),
    ("'X, não Y'", r"\bnão\s+[^,.;:?!]{1,40},\s*(mas|e sim)\b"),
    ("'X, não Y'", r",\s*(e\s+)?não\s+(em|no|na|nos|nas|de|do|da|dos|das|um|uma|o|a|os|as|por|para|como|só|apenas)\b"),
    ("'X, not Y'", r"\b(is|are|was|it's|isn't|aren't)\s+not\b[^.;:?!]{0,80}[,;]\s*(it's|it is|but|they)\b"),
    ("'X, not Y'", r"\bnot\s+[^,.;:?!]{1,40},\s*but\b"),
    ("'X, not Y'", r"\b(it's|it is|this is) not about\b"),
    ("'X, not Y'", r",\s*not\s+(in|on|at|a|an|the|by|for|from|just|only)\b"),
    ("numeração dentro do parágrafo", r"\(1\).*\(2\)"),
    ("frase de moral ou de efeito", r"\b(o ponto é|em resumo|em suma|a lição é|moral da história|no fim das contas)\b"),
    ("frase de moral ou de efeito", r"\b(the point is|in short|the takeaway|takeaways?|key insight|the bottom line)\b"),
    ("molde de IA", r"\bTL;?DR\b"),
    ("molde de IA", r"\b(como foi calculado|how it was computed)\s*:"),
    ("abertura genérica", r"\b(este|esse|o presente) (documento|relatório|texto) (tem como objetivo|visa|busca|pretende)\b"),
    ("abertura genérica", r"\bthis (document|report|doc) (aims|seeks|intends) to\b"),
    ("gentileza de máquina", r"\b(espero que (isso )?ajude|ótima pergunta|excelente pergunta|fico à disposição)\b"),
    ("gentileza de máquina", r"\b(hope this helps|great question|happy to help)\b"),
    ("absoluto (só se for literal)", r"\b(todos?|todas?|sempre|nunca|jamais|inteir[oa]s?|pelo menos|nenhum[a]?)\b"),
    ("absoluto (só se for literal)", r"\b(every|always|never|whole|at least|none)\b"),
    ("verbo de metáfora", r"\b(fica em|ficou em|chega a|chegou a|gira em torno de|os dados mostram|os números mostram)\b"),
    ("verbo de metáfora", r"\b(reads (high|low)|sits at|lands at|comes in at|the data shows?)\b"),
    ("palavra a cortar", r"\b(genuinamente|honestamente|verdadeiramente|crucialmente|vale (notar|ressaltar|destacar|lembrar))\b"),
    ("palavra a cortar", r"\b(genuinely|honestly|truly|squarely|starkly|decisively|comfortably|mechanically|delve|pivotal|seamless(ly)?|underscores?|nuanced|striking|it is worth noting)\b"),
]

# No máximo uma vez por documento.
ESCRITORIO = (
    r"\b(chave|crucial|cruciais|robust[oa]s?|significativ[oa]s?|cenário|alavancar|destravar|claramente|de fato|"
    r"key|robust|meaningful|landscape|leverage|unlock|clearly|in fact)\b"
)

ROTULO_NEGRITO = re.compile(r"^\s*(?:[-*+]\s+|\d+\.\s+)?\*\*[^*\n]{1,60}(:\*\*|\*\*\s*:)")
NUMERO = re.compile(r"(?<![\w#])[~+\-]?(?:R\$\s?|\$\s?)?\d[\d.,/:]*\d|(?<![\w#])\d")
PAR_ANTES_DEPOIS = re.compile(r"(\S*\d\S*)\s*(?:→|->)\s*(\S*\d\S*)")
FIM_DE_FRASE = re.compile(r"(?<=[.!?])\s+(?=[\"“(]?[A-ZÁÉÍÓÚÂÊÔÃÕÇ])")


def blocos(linhas):
    """Devolve (linha_inicial, [linhas]) de cada bloco de texto, pulando código e tabelas."""
    bloco, inicio, em_codigo = [], 0, False
    for n, linha in enumerate(linhas, 1):
        s = linha.strip()
        if s.startswith("```"):
            em_codigo = not em_codigo
            s = ""
        if em_codigo or s.startswith("|") or not s:
            if bloco:
                yield inicio, bloco
                bloco = []
            continue
        if not bloco:
            inicio = n
        bloco.append(linha.rstrip("\n"))
    if bloco:
        yield inicio, bloco


def eh_prosa(linha):
    s = linha.lstrip()
    return not (s.startswith("#") or re.match(r"([-*+]|\d+\.)\s", s) or s.startswith(">"))


def conta_numeros(frase):
    frase = PAR_ANTES_DEPOIS.sub(" 0 ", frase)
    return len(NUMERO.findall(frase))


def recorte(texto, tamanho=70):
    texto = " ".join(texto.split())
    return texto if len(texto) <= tamanho else texto[: tamanho - 1] + "…"


def verifica(caminho):
    with open(caminho, encoding="utf-8") as f:
        linhas = f.readlines()
    achados = []

    def aponta(linha, regra, trecho):
        achados.append((linha, regra, recorte(trecho)))

    escritorio = {}
    ultima_prosa = None

    for inicio, bloco in blocos(linhas):
        for i, linha in enumerate(bloco):
            n = inicio + i
            if ROTULO_NEGRITO.search(linha):
                aponta(n, "linha abrindo com rótulo em negrito", linha)
            for regra, exp in PADROES:
                for m in re.finditer(exp, linha, flags=re.IGNORECASE):
                    a = max(0, m.start() - 25)
                    aponta(n, regra, linha[a : m.end() + 25])
            for m in re.finditer(ESCRITORIO, linha, flags=re.IGNORECASE):
                escritorio.setdefault(m.group(0).lower(), []).append(n)

        if not all(eh_prosa(l) for l in bloco):
            # listas e títulos: só o limite de números, por linha
            for i, linha in enumerate(bloco):
                if not linha.lstrip().startswith("#"):
                    corpo = re.sub(r"^\s*([-*+]|\d+\.)\s+", "", linha)
                    for frase in FIM_DE_FRASE.split(corpo):
                        if conta_numeros(frase) > MAX_NUMEROS_POR_FRASE:
                            aponta(inicio + i, f"mais de {MAX_NUMEROS_POR_FRASE} números na frase", frase)
                    ultima_prosa = (inicio + i, linha)
            continue

        paragrafo = " ".join(l.strip() for l in bloco)
        ultima_prosa = (inicio + len(bloco) - 1, paragrafo)
        frases = [f for f in FIM_DE_FRASE.split(paragrafo) if f.strip()]

        if len(frases) > 1 and len(frases[0].split()) < MIN_PALAVRAS_NA_ABERTURA:
            aponta(inicio, "frase curta abrindo o parágrafo", frases[0])
        for frase in frases:
            if conta_numeros(frase) > MAX_NUMEROS_POR_FRASE:
                aponta(inicio, f"mais de {MAX_NUMEROS_POR_FRASE} números na frase", frase)
        if paragrafo.count("(") > MAX_PARENTESES_POR_PARAGRAFO:
            aponta(inicio, "mais de um parêntese no parágrafo", paragrafo)

    for palavra, onde in sorted(escritorio.items()):
        if len(onde) > 1:
            aponta(onde[1], f"palavra de escritório repetida ({len(onde)}x)", palavra)

    if ultima_prosa and ultima_prosa[1].rstrip().rstrip("*_\"”)").endswith("?"):
        aponta(ultima_prosa[0], "texto termina com pergunta", ultima_prosa[1][-70:])

    return sorted(achados)


def main(caminhos):
    if not caminhos:
        print(__doc__)
        return 2
    total = 0
    for caminho in caminhos:
        achados = verifica(caminho)
        total += len(achados)
        print(f"{caminho}: {len(achados)} suspeita(s)")
        for linha, regra, trecho in achados:
            print(f"  linha {linha}: {regra}: {trecho}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
