from __future__ import annotations
from typing import Dict, List, Set
from collections import defaultdict, deque

# Determina los símbolos anulables de la gramática
def _nullable_symbols(G: Dict[str, List[List[str]]], start_symbol: str) -> Set[str]:
    nullable: Set[str] = set()
    changed = True
    while changed:
        changed = False
        for A, rhss in G.items():
            if A in nullable:
                continue
            for rhs in rhss:
                if rhs == ["ε"] or all((X in nullable) for X in rhs):
                    nullable.add(A)
                    changed = True
                    break
    return nullable

# Elimina epsilon-producciones (excepto S -> ε)
def remove_epsilons(G: Dict[str, List[List[str]]], start_symbol: str) -> Dict[str, List[List[str]]]:
    N = _nullable_symbols(G, start_symbol)
    newG: Dict[str, List[List[str]]] = {}
    for A, rhss in G.items():
        out: Set[tuple[str, ...]] = set()
        for rhs in rhss:
            if rhs == ["ε"]:
                continue
            positions = [i for i, x in enumerate(rhs) if x in N]
            m = 1 << len(positions)
            for mask in range(m):
                cand = list(rhs)
                for bit, pos in enumerate(positions):
                    if (mask >> bit) & 1:
                        cand[pos] = None
                cand2 = tuple(x for x in cand if x is not None)
                if len(cand2) == 0:
                    if A == start_symbol:
                        out.add(("ε",))
                else:
                    out.add(cand2)
        if out:
            newG[A] = [list(t) for t in sorted(out)]
    if start_symbol in N:
        newG.setdefault(start_symbol, [])
        if ["ε"] not in newG[start_symbol]:
            newG[start_symbol].append(["ε"])
    return newG

# Elimina producciones unitarias (A -> B)
def remove_unit_productions(G: Dict[str, List[List[str]]]) -> Dict[str, List[List[str]]]:
    V = set(G.keys())
    unit = {A: set() for A in V}
    non_unit = {A: [] for A in V}
    for A, rhss in G.items():
        for rhs in rhss:
            if len(rhs) == 1 and rhs[0] in V:
                unit[A].add(rhs[0])
            else:
                non_unit[A].append(rhs)

    # Calcula el cierre transitivo de producciones unitarias
    closure = {A: set() for A in V}
    for A in V:
        q = deque([A])
        seen = set()
        while q:
            X = q.popleft()
            for Y in unit.get(X, ()):
                if Y not in seen:
                    seen.add(Y)
                    q.append(Y)
        seen.discard(A)
        closure[A] = seen

    # Combina reglas no unitarias heredadas
    out = {A: list(non_unit[A]) for A in V}
    for A in V:
        for B in closure[A]:
            for rhs in non_unit.get(B, ()):
                if rhs not in out[A]:
                    out[A].append(rhs)
    return out

# Elimina símbolos no productivos y no alcanzables
def _productive(G: Dict[str, List[List[str]]]) -> Set[str]:
    V = set(G.keys())
    prod: Set[str] = set()
    changed = True
    while changed:
        changed = False
        for A, rhss in G.items():
            if A in prod:
                continue
            for rhs in rhss:
                ok = True
                for x in rhs:
                    if x in V and x not in prod:
                        ok = False
                        break
                if ok:
                    prod.add(A)
                    changed = True
                    break
    return prod

# Calcula símbolos alcanzables desde el símbolo inicial
def _reachable(G: Dict[str, List[List[str]]], start: str) -> Set[str]:
    V = set(G.keys())
    reach = {start}
    q = deque([start])
    while q:
        A = q.popleft()
        for rhs in G.get(A, ()):
            for x in rhs:
                if x in V and x not in reach:
                    reach.add(x)
                    q.append(x)
    return reach

# Remueve reglas con símbolos inútiles
def prune_useless(G: Dict[str, List[List[str]]], start: str) -> Dict[str, List[List[str]]]:
    V = set(G.keys())
    prod = _productive(G)
    G1 = {A: [rhs for rhs in rhss if all((x not in V) or (x in prod) for x in rhs)]
          for A, rhss in G.items() if A in prod}
    reach = _reachable(G1, start)
    G2 = {A: rhss for A, rhss in G1.items() if A in reach}
    return G2
