from __future__ import annotations
from typing import Dict, List, Tuple
import re

# Expresiones regulares para detectar la flecha en las reglas
_ALLOWED_ARROW = re.compile(r"\s*(->|→|−>|-\s*>|→)\s*")

# Separa el lado derecho de una producción en símbolos individuales
def _split_rhs(rhs: str) -> List[str]:
    rhs = rhs.strip()
    if rhs == "ε" or rhs == "e":
        return ["ε"]
    if " " in rhs:
        return [tok for tok in rhs.split(" ") if tok]
    return [rhs] if rhs else ["ε"]

# Analiza una línea y devuelve (no terminal, lista de producciones)
def parse_line(line: str) -> Tuple[str, List[List[str]]]:
    line = line.strip().strip('"').strip("'")
    # Normaliza distintos tipos de flechas a '->'
    line = _ALLOWED_ARROW.sub(" -> ", line)
    if "->" not in line:
        raise ValueError(f"Falta '->' en: {line}")

    lhs, rhs = line.split("->", 1)
    A = lhs.strip()
    # Verifica que el símbolo izquierdo sea válido
    if not A or " " in A or not A[0].isupper():
        raise ValueError(f"No-terminal inválido: '{A}'")

    # Divide las alternativas separadas por '|'
    alts = [alt.strip() for alt in rhs.split("|")]
    prods: List[List[str]] = []
    for alt in alts:
        if alt == "":
            prods.append(["ε"])  # Producción vacía
        else:
            prods.append(_split_rhs(alt))
    return A, prods

# Lee la gramática desde un archivo de texto
def read_grammar_file(path) -> Tuple[Dict[str, List[List[str]]], str]:
    rules: Dict[str, List[List[str]]] = {}
    start_symbol: str | None = None

    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            A, prods = parse_line(s)
            if start_symbol is None:
                start_symbol = A
            rules.setdefault(A, []).extend(prods)

    # Si no se encuentra símbolo inicial, se usa S por defecto
    if start_symbol is None:
        start_symbol = "S"

    return rules, start_symbol
