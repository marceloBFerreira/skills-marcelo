#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Confere o tamanho das descrições das skills (motivo e regra em ../skills.md).

Uso: uv run conferir_descricoes.py [pasta de skills]     (padrão: .claude/skills)
Sai com código 1 se alguma descrição, ou a soma, passar do limite.
"""

import sys
from pathlib import Path

import yaml

LIMITE = 380
LIMITE_SOMA = 15_000  # metade dos ~30 mil caracteres medidos; o resto é das skills de fora do repositório

sys.stdout.reconfigure(encoding="utf-8")
pasta = Path(sys.argv[1] if len(sys.argv) > 1 else ".claude/skills")
arquivos = sorted(pasta.glob("*/SKILL.md"))
if not arquivos:
    sys.exit(f"Nenhuma skill em {pasta}")

soma, erros = 0, 0
for arquivo in arquivos:
    cabecalho = yaml.safe_load(arquivo.read_text(encoding="utf-8").split("\n---", 1)[0].removeprefix("---"))
    tamanho = len(cabecalho.get("description") or "")
    soma += tamanho
    if not 0 < tamanho <= LIMITE:
        erros += 1
        print(f"CORRIGIR  {arquivo.parent.name}: {tamanho} caracteres (de 1 a {LIMITE})")

print(f"{len(arquivos)} skills, soma {soma} de {LIMITE_SOMA} caracteres")
if erros or soma > LIMITE_SOMA:
    sys.exit(1)
print("OK")
