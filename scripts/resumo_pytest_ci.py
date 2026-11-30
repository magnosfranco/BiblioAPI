"""Lê o JUnit do pytest e escreve o resumo na página do GitHub Actions."""

from __future__ import annotations

import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def resumir(caminho: Path) -> str:
    raiz = ET.parse(caminho).getroot()
    suites = [raiz] if raiz.tag == "testsuite" else list(raiz.findall("testsuite"))
    casos: list[ET.Element] = []
    for suite in suites:
        casos.extend(suite.findall("testcase"))

    falhas: list[str] = []
    pulados = 0
    for caso in casos:
        nome = f"{caso.get('classname', '')}::{caso.get('name', '')}"
        if caso.find("failure") is not None or caso.find("error") is not None:
            falhas.append(nome)
        elif caso.find("skipped") is not None:
            pulados += 1

    total = len(casos)
    passou = total - len(falhas) - pulados
    linhas = [
        "## Pytest",
        "",
        f"- Total: {total}",
        f"- Passou: {passou}",
        f"- Falhou: {len(falhas)}",
        f"- Pulou: {pulados}",
    ]
    if falhas:
        linhas.extend(["", "### Falhas", ""])
        linhas.extend(f"- `{nome}`" for nome in falhas)
    return "\n".join(linhas) + "\n"


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    caminho = Path(argv[0] if argv else "reports/pytest.xml")
    if not caminho.is_file():
        texto = f"## Pytest\n\nRelatório não encontrado em `{caminho}`.\n"
    else:
        texto = resumir(caminho)
    print(texto, end="")
    destino = os.environ.get("GITHUB_STEP_SUMMARY")
    if destino:
        with Path(destino).open("a", encoding="utf-8") as arquivo:
            arquivo.write(texto)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
