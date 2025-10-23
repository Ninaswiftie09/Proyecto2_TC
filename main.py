from __future__ import annotations
import sys, time
from pathlib import Path
from src.io_grammar import read_grammar_file
from src.simplify import remove_epsilons, remove_unit_productions, prune_useless
from src.cnf import terminalize_and_binarize
from src.cyk import cyk_parse
from src.trees import build_one_tree, tree_to_bracketed

# Convierte la gramática original a CNF paso por paso 
def to_cnf_pipeline(G: dict, start: str = "S") -> tuple[dict, dict, dict, str]:
    # Elimina epsilon-producciones, unitarias y símbolos inútiles
    G1 = remove_epsilons(G, start_symbol=start)
    G2 = remove_unit_productions(G1)
    G3 = prune_useless(G2, start)
    # Convierte la gramática a CNF y genera los mapas terminal/binario
    P_term, P_bin, cnf_debug = terminalize_and_binarize(G3, start)
    return P_term, P_bin, cnf_debug, start

def main() -> int:
    # Busca el archivo grammar.txt en la carpeta del proyecto
    grammar_path = Path("grammar.txt")
    if not grammar_path.exists():
        print("No se encontró el archivo 'grammar.txt' en la carpeta del proyecto.")
        return 1

    # Lee la gramática desde el archivo
    G, start = read_grammar_file(grammar_path)
    print("Gramática cargada correctamente.")
    print("Símbolo inicial:", start)

    # Convierte la gramática a CNF
    P_term, P_bin, cnf_dbg, S = to_cnf_pipeline(G, start)
    print("Gramática convertida a CNF.\n")

    # Permite ingresar oraciones una por una hasta escribir 'salir'
    print("Escribe una oración en inglés para validar (o 'salir' para terminar):")
    while True:
        sentence = input("Oración: ").strip()
        if not sentence:
            continue
        if sentence.lower() in {"salir", "exit", "quit"}:
            print("Adiós!")
            break

        # Convierte la oración en tokens en minúsculas
        tokens = [t.lower() for t in sentence.split() if t]

        # Ejecuta el algoritmo CYK y mide el tiempo
        t0 = time.perf_counter()
        T, accepts, backs = cyk_parse(tokens, S, P_term, P_bin)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0

        # Muestra los resultados en consola
        print("\n== RESULTADO CYK ==")
        print("Oración:", sentence)
        print("Acepta:", "SÍ pertenece al lenguaje" if accepts else "NO pertenece al lenguaje")
        print(f"Tiempo: {elapsed_ms:.3f} ms")

        # Si pertenece al lenguaje, genera el árbol de parseo
        if accepts:
            tree = build_one_tree(tokens, S, backs)
            if tree:
                print("\nÁrbol de parseo (bracketed):")
                print(tree_to_bracketed(tree))
        print("-" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
