from __future__ import annotations
from typing import Dict, Set, Tuple, List, DefaultDict
from collections import defaultdict

# Tabla principal y estructura de retroceso (backpointers)
Table = List[List[Set[str]]]
Back = Dict[Tuple[int, int, str], List[Tuple[str, tuple]]]

# Implementación del algoritmo CYK
def cyk_parse(tokens: List[str], S: str,
              P_term: Dict[str, Set[str]],
              P_bin: Dict[Tuple[str, str], Set[str]]
              ) -> tuple[Table, bool, Back]:
    n = len(tokens)
    T: Table = [[set() for _ in range(n+1)] for _ in range(n)]
    back: Back = defaultdict(list)

    # Caso base: cadena vacía
    if n == 0:
        return T, False, back

    # Inicializa la tabla con las reglas terminales
    for i, w in enumerate(tokens):
        for A in P_term.get(w, ()):  # Si existe A -> w
            T[i][1].add(A)
            back[(i, 1, A)].append(("T", (w,)))

    # Fase recursiva del algoritmo (programación dinámica)
    for L in range(2, n+1):      # Longitud del span
        for i in range(0, n-L+1):  # Posición inicial
            for k in range(1, L):  # Punto de partición
                left = T[i][k]
                right = T[i+k][L-k]
                if not left or not right:
                    continue
                for B in left:
                    for C in right:
                        for A in P_bin.get((B, C), ()):  # Si A -> B C
                            T[i][L].add(A)
                            back[(i, L, A)].append(("SPLIT", (k, B, C)))

    # Devuelve la tabla, si acepta, y los backpointers
    accepts = (S in T[0][n])
    return T, accepts, back
