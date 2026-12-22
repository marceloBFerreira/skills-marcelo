# /// script
# requires-python = ">=3.10"
# ///
"""Extrai só o que cada sessão do Claude Code tem de novo em relação à sessão atual.

Um fork copia as mensagens da origem com o mesmo uuid. Tirando os uuids que a sessão atual já tem (e os que já saíram
em outra sessão da lista), sobra o que é novo. Só leitura.

    uv run extrair.py --atual <id da sessão atual> --saida <pasta> "título ou id" ["título ou id" ...]
"""
import argparse
import glob
import json
import os
import re
import sys

PROJETOS = os.path.expanduser(os.environ.get("CLAUDE_CONFIG_DIR", "~/.claude")) + "/projects"
# O app de desktop guarda aqui o título de cada sessão e os arquivos que ela já usou.
APP = [
    os.path.expanduser("~/Library/Application Support/Claude/claude-code-sessions"),
    os.path.join(os.environ.get("APPDATA", ""), "Claude", "claude-code-sessions"),
]
PARTE = 60_000  # caracteres por arquivo, para caber em uma leitura


def sessoes_do_app():
    for raiz in APP:
        for f in glob.glob(raiz + "/**/local_*.json", recursive=True):
            try:
                d = json.load(open(f, encoding="utf-8"))
            except (OSError, ValueError):
                continue
            ids = [*d.get("priorCliSessionIds", []), d.get("cliSessionId")]
            yield {"id": d.get("sessionId", ""), "titulo": d.get("title") or "", "pasta": d.get("cwd") or "",
                   "arquivada": bool(d.get("isArchived")), "ids": [i for i in dict.fromkeys(ids) if i]}


def arquivos(ids):
    return [f for i in ids for f in glob.glob(f"{PROJETOS}/*/{glob.escape(i)}.jsonl")]


def achar(pedido, app):
    """Aceita id do app (local_...), id do arquivo, título exato ou pedaço do título."""
    p = pedido.strip().lower()
    for teste in (lambda s: p == s["id"].lower() or p in s["ids"], lambda s: p == s["titulo"].lower(),
                  lambda s: p in s["titulo"].lower()):
        achadas = [s for s in app if teste(s)]
        if len(achadas) == 1:
            return achadas[0]
        if achadas:
            print(f'"{pedido}" combina com mais de uma sessão. Use o id:', file=sys.stderr)
            for s in achadas:
                print(f'  {s["id"]}  {s["titulo"]}  ({s["pasta"]}{", arquivada" if s["arquivada"] else ""})', file=sys.stderr)
            sys.exit(2)
    if arquivos([p]):
        return {"id": p, "titulo": p, "pasta": "", "ids": [p]}
    sys.exit(f'Não achei a sessão "{pedido}". Sessão da nuvem ou de outro computador não fica gravada aqui.')


def linhas(ids):
    for f in arquivos(ids):
        with open(f, encoding="utf-8") as fh:
            for linha in fh:
                try:
                    yield json.loads(linha)
                except ValueError:
                    continue


def limpar(t):
    return re.sub(r"<system-reminder.*?</system-reminder[^>]*>", "", t, flags=re.S).strip()


def acao(b):
    e = b.get("input") or {}
    alvo = next((e[k] for k in ("description", "file_path", "url", "query", "skill", "title") if isinstance(e.get(k), str)), "")
    return f'- [{b.get("name")}] {" ".join(alvo.split())[:200]}'


def texto(d):
    """Mensagens inteiras. Ação vira uma linha. Resultado de ferramenta fica de fora."""
    if d.get("type") == "attachment":  # mensagem que a pessoa mandou enquanto o Claude trabalhava
        a = d.get("attachment") or {}
        if a.get("type") != "queued_command" or a.get("commandMode") not in (None, "prompt"):
            return ""
        papel, conteudo = "user", a.get("prompt") or ""
    elif d.get("type") in ("user", "assistant"):
        if d.get("isMeta") or d.get("isCompactSummary"):
            return ""
        papel, conteudo = d["type"], (d.get("message") or {}).get("content") or ""
    else:
        return ""
    if isinstance(conteudo, str):
        conteudo = [{"type": "text", "text": conteudo}]
    falas = [t for b in conteudo if b.get("type") == "text" and (t := limpar(b.get("text", "")))]
    if any(b.get("type") == "image" for b in conteudo):
        falas.append("[imagem]")
    acoes = [acao(b) for b in conteudo if b.get("type") == "tool_use"]
    if not falas and not acoes:
        return ""
    if not falas:
        return "\n".join(acoes)
    origem = d.get("origin") or (d.get("attachment") or {}).get("origin") or {}
    tipo = origem.get("kind") if isinstance(origem, dict) else None
    quem = "CLAUDE" if papel == "assistant" else "PESSOA" if tipo in (None, "human") else f"AUTOMÁTICO ({tipo})"
    return "\n".join([f'\n### {quem} · {d.get("timestamp", "")[:16]}', *falas, *acoes])


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--atual", required=True)
    a.add_argument("--saida", required=True)
    a.add_argument("sessoes", nargs="+")
    a = a.parse_args()
    app = list(sessoes_do_app())
    atual = next((s for s in app if a.atual in s["ids"] or a.atual == s["id"]), {"ids": [a.atual], "id": a.atual})
    if not arquivos(atual["ids"]):
        sys.exit("Não achei a sessão atual; sem ela não dá para saber o que é novo.")
    vistos = {d["uuid"] for d in linhas(atual["ids"]) if d.get("uuid")}
    os.makedirs(a.saida, exist_ok=True)
    pedidas = {s["id"]: s for s in (achar(p, app) for p in a.sessoes)}
    pedidas.pop(atual["id"], None)
    for n, s in enumerate(pedidas.values(), 1):
        blocos, repetidas = [], 0
        for d in linhas(s["ids"]):
            u = d.get("uuid")
            if not u or d.get("isSidechain"):
                continue
            if u in vistos:
                repetidas += d.get("type") in ("user", "assistant")
                continue
            vistos.add(u)
            if t := texto(d):
                blocos.append(t)
        partes, tamanho = [[]], 0
        for b in blocos:
            if tamanho and tamanho + len(b) > PARTE:
                partes.append([])
                tamanho = 0
            partes[-1].append(b)
            tamanho += len(b) + 1
        print(f'\n{n}. {s["titulo"]} ({s["id"]})')
        print(f"   {repetidas} mensagens já estavam nesta conversa ou em outra da lista"
              + ("" if repetidas else " (não é fork desta conversa: vem inteira)"))
        total = sum(map(len, blocos))
        print(f"   novo: {total:,} caracteres, uns {total // 3500 or 1} mil tokens")
        for i, p in enumerate(partes if blocos else [], 1):
            f = os.path.join(a.saida, f"{n:02d}_{i:02d}.md")
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(f'# {s["titulo"]} · parte {i} de {len(partes)}\n' + "\n".join(p) + "\n")
            print("   ler:", f)
        print("   original:", *arquivos(s["ids"]))


if __name__ == "__main__":
    main()
