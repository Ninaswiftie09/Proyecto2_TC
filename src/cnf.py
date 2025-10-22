from __future__ import annotations
from typing import Dict, List, Set, Tuple
from collections import defaultdict

# Convierte una gramática en su Forma Normal de Chomsky
def terminalize_and_binarize(G: Dict[str, List[List[str]]], start: str):
    V = set(G.keys())
    P_term: Dict[str, Set[str]] = defaultdict(set)
    temp_rules: Dict[str, List[List[str]]] = {A: [] for A in V}

    # Reemplaza terminales dentro de reglas largas por preterminales T_x
    tmap: Dict[str, str] = {}
    def get_T(tok: str) -> str:
        if tok not in tmap:
            base = f"T_{tok}" if tok.isalpha() else f"Tt_{len(tmap)+1}"
            tmap[tok] = base
        return tmap[tok]

    for A, rhss in G.items():
        for rhs in rhss:
            if len(rhs) >= 2:
                rhs2: List[str] = []
                for sym in rhs:
                    if sym not in V and sym != "ε":
                        rhs2.append(get_T(sym))
                    else:
                        rhs2.append(sym)
                temp_rules[A].append(rhs2)
            else:
                temp_rules[A].append(rhs)

    # Agrega reglas preterminales T_x -> x
    for a, T in tmap.items():
        temp_rules.setdefault(T, []).append([a])

    # Binariza reglas de longitud mayor a 2
    Gbin: Dict[str, List[List[str]]] = {A: [] for A in temp_rules.keys()}
    fresh_id = 1
    def fresh() -> str:
        nonlocal fresh_id
        Z = f"X{fresh_id}"
        fresh_id += 1
        while Z in Gbin or Z in temp_rules:
            Z = f"X{fresh_id}"
            fresh_id += 1
        return Z

    for A, rhss in temp_rules.items():
        for rhs in rhss:
            if rhs == ["ε"] and A == start:
                Gbin[A].append(rhs)
            elif len(rhs) <= 2:
                Gbin[A].append(rhs)
            else:
                prev = rhs[0]
                rest = rhs[1:]
                Z = fresh()
                Gbin[A].append([prev, Z])
                for i in range(len(rest) - 2):
                    nxt = fresh()
                    Gbin.setdefault(Z, []).append([rest[i], nxt])
                    Z = nxt
                Gbin.setdefault(Z, []).append([rest[-2], rest[-1]])

    # Construye los mapas terminal y binario
    V2 = set(Gbin.keys())
    P_bin: Dict[tuple[str, str], Set[str]] = defaultdict(set)
    for A, rhss in Gbin.items():
        for rhs in rhss:
            if len(rhs) == 1 and rhs[0] != "ε":
                a = rhs[0]
                if a not in V2:
                    P_term[a].add(A)
            elif len(rhs) == 2:
                B, C = rhs
                P_bin[(B, C)].add(A)
            elif rhs == ["ε"] and A == start:
                pass
            else:
                raise ValueError(f"No-CNF: {A} -> {rhs}")
    return P_term, P_bin, Gbin
