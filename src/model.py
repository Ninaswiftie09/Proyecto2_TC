from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Set, Tuple

# Representa una gramática libre de contexto con sus reglas
@dataclass
class Grammar:
    rules: Dict[str, List[List[str]]]
    start: str = "S"

# Representa la gramática en forma normal de Chomsky (CNF)
@dataclass
class CNF:
    start: str
    # Reglas terminales: a -> {A}
    P_term: Dict[str, Set[str]] = field(default_factory=dict)
    # Reglas binarias: (B, C) -> {A}
    P_bin: Dict[Tuple[str, str], Set[str]] = field(default_factory=dict)
