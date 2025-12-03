#!/usr/bin/env python3
"""
Script para listar todos los distritos disponibles en el grafo
para que el usuario sepa qué valores usar en Dijkstra.
"""
import sys
import os
from pathlib import Path

# Ensure imports work
sys.path.insert(0, str(Path(__file__).parent))

from codigo.complex_grafo import cargar_datos_y_generar_grafos, normalize_string

# Paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / 'datos'
plantaciones_csv = DATA_DIR / 'plantaciones-2021-1.csv'
conexiones_csv = DATA_DIR / 'conexiones.csv'

print("Cargando grafos...")
G_viz, G_bfs, G_viz_distritos, G_dijkstra = cargar_datos_y_generar_grafos(
    plantaciones_csv, 
    conexiones_csv
)

# Get all district nodes from G_dijkstra (the one used for Dijkstra algorithm)
distritos = sorted([n for n in G_dijkstra.nodes()])

print(f"\n{'='*60}")
print(f"DISTRITOS DISPONIBLES PARA DIJKSTRA ({len(distritos)} nodos)")
print(f"{'='*60}\n")
print("Puedes usar CUALQUIERA de estos nombres como Nodo Inicio o Nodo Destino:\n")

# Print in columns
for i, distrito in enumerate(distritos, 1):
    print(f"{i:3d}. {distrito}")

print(f"\n{'='*60}")
print("EJEMPLOS DE RUTAS QUE FUNCIONAN:")
print(f"{'='*60}")
print(f"  Inicio: CUSCO          →  Destino: PAUCARTAMBO")
print(f"  Inicio: OCUMAL         →  Destino: GRANADA")
print(f"  Inicio: CAJAMARCA      →  Destino: HUARANGO")
print(f"{'='*60}\n")
