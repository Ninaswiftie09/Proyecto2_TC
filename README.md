# Proyecto 2 – Teoría de la Computación

Este proyecto implementa un **analizador sintáctico** basado en el algoritmo **CYK (Cocke–Younger–Kasami)**, aplicando previamente la **conversión de una gramática libre de contexto (CFG) a su Forma Normal de Chomsky (CNF)**.

---

## Estructura del Repositorio

```
Proyecto2_TC/
├── main.py
├── grammar.txt
├── test_sentences.txt
└── src/
    ├── io_grammar.py
    ├── simplify.py
    ├── cnf.py
    ├── cyk.py
    ├── trees.py
    └── model.py
```

---

## Descripción de Módulos

- **main.py:** Programa principal. Permite ingresar oraciones por consola, verifica si pertenecen al lenguaje y muestra el árbol de parseo.
- **io_grammar.py:** Lee y valida la gramática desde un archivo `.txt`.
- **simplify.py:** Elimina producciones epsilon, unitarias y símbolos inútiles.
- **cnf.py:** Convierte la gramática resultante en Forma Normal de Chomsky (CNF).
- **cyk.py:** Implementa el algoritmo CYK mediante programación dinámica.
- **trees.py:** Reconstruye y muestra el árbol de parseo en formato *bracketed*.
- **model.py:** Contiene las estructuras de datos básicas utilizadas.

---

## Cómo Ejecutarlo

### 1️ Requisitos previos

Tener instalado **Python 3.10 o superior**.  
Se puede verificar con:

```bash
python --version
```

No se requieren librerías externas; solo módulos estándar de Python.

---

### 2️ Colocar archivos en el proyecto

En la carpeta principal debe haber al menos:

- `grammar.txt` → contiene la gramática libre de contexto en formato `A -> α | β`
- `test_sentences.txt` →  contiene oraciones para probar

Ejemplo de `grammar.txt`:

```
S -> NP VP
VP -> VP PP | V NP | eats | drinks | cuts | cooks
PP -> P NP
NP -> Det N | he | she
V -> eats | drinks | cuts | cooks
P -> in | with
N -> cat | dog | beer | cake | juice | meat | soup | fork | knife | oven | spoon
Det -> a | the
```

---

### 3️ Ejecutar el programa

Abrir una terminal dentro de la carpeta del proyecto y ejecutar:

```bash
python main.py
```

El programa cargará la gramática y luego pedirá ingresar oraciones una por una:

```
Escribir una oración en inglés para validar (o 'salir' para terminar):
Oración: She eats a cake with a fork
```

Salida esperada:

```
== RESULTADO CYK ==
Oración: She eats a cake with a fork
Acepta: SÍ pertenece al lenguaje
Tiempo: 2.513 ms

Árbol de parseo (bracketed):
(S (NP (Det she)) (VP (V eats) (NP (Det a) (N cake)) (PP (P with) (NP (Det a) (N fork)))))
```

Para salir, escribir `salir` o `exit`.

---

## Detalles Técnicos

- El programa implementa las tres fases de simplificación de gramáticas antes de aplicar CYK.
- Utiliza **estructuras tipo diccionario y listas** para mantener reglas y producciones.
- El árbol de parseo se genera a partir de los *backpointers* guardados durante la ejecución del algoritmo.

---

## Integrantes

- **Nina Nájera Marakovits – 231088**  
- **Jorge Palacios - 231385**

---
