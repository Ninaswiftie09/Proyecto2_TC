from __future__ import annotations
from typing import Dict, List, Tuple, Optional

# Diccionario que guarda los backpointers del algoritmo CYK
Back = Dict[tuple[int, int, str], List[Tuple[str, tuple]]]

# Clase para representar los nodos del árbol de parseo
class Node:
    def __init__(self, label: str, children: Optional[List['Node']] = None, token: Optional[str] = None):
        self.label = label          # No terminal asociado al nodo
        self.children = children or []  # Hijos del nodo (otros Node)
        self.token = token          # Token terminal (si aplica)

# Reconstruye un árbol de parseo a partir de los backpointers
def build_one_tree(tokens: List[str], S: str, back: Back) -> Optional[Node]:
    n = len(tokens)

    # Función recursiva que reconstruye el árbol desde los índices
    def build(i: int, L: int, A: str) -> Optional[Node]:
        if (i, L, A) not in back:
            return None
        for tag, info in back[(i, L, A)]:
            if tag == "T":  # Caso base: producción terminal
                (w,) = info
                return Node(A, token=w)
            if tag == "SPLIT":  # Caso recursivo: producción binaria
                k, B, C = info
                left = build(i, k, B)
                right = build(i+k, L-k, C)
                if left and right:
                    return Node(A, [left, right])
        return None

    # Construye el árbol desde la raíz (símbolo inicial)
    return build(0, n, S)

# Convierte el árbol a formato bracketed (entre paréntesis)
def tree_to_bracketed(t: Node) -> str:
    if t.token is not None:
        return f"({t.label} {t.token})"
    return f"({t.label} {' '.join(tree_to_bracketed(c) for c in t.children)})"
