#!/usr/bin/env python3
"""Inspect the district graph and check for CUSCO and PAUCARTAMBO nodes."""
from pathlib import Path
from codigo.complex_grafo import cargar_datos_y_generar_grafos, normalize_string
import os

# Find CSV
csv_candidates = [
    Path('datos/plantaciones-2021-1.csv'),
    Path('datos/plantaciones 2021.csv')
]
csv_path = None
for c in csv_candidates:
    if c.exists():
        csv_path = c
        break

if not csv_path:
    print("CSV not found")
    exit(1)

conexiones_path = Path('datos/conexiones.csv') if Path('datos/conexiones.csv').exists() else None
G_viz, G_bfs, G_viz_distritos, G_dijkstra = cargar_datos_y_generar_grafos(csv_path, conexiones_path)

print(f"G_dijkstra nodes: {G_dijkstra.number_of_nodes()}")
print(f"G_dijkstra edges: {G_dijkstra.number_of_edges()}")
print("\nFirst 20 node IDs:")
for i, n in enumerate(list(G_dijkstra.nodes())[:20]):
    print(f"  {n}")

# Check if CUSCO and PAUCARTAMBO exist
start = normalize_string('CUSCO')
end = normalize_string('PAUCARTAMBO')
print(f"\nLooking for '{start}' and '{end}'...")
print(f"  '{start}' in G_dijkstra: {start in G_dijkstra}")
print(f"  '{end}' in G_dijkstra: {end in G_dijkstra}")

# Try to find path
if start in G_dijkstra and end in G_dijkstra:
    try:
        import networkx as nx
        path = nx.shortest_path(G_dijkstra, start, end)
        print(f"\nPath found: {path}")
    except nx.NetworkXNoPath:
        print(f"\nNo path between {start} and {end}")
    except Exception as e:
        print(f"\nError finding path: {e}")
else:
    print(f"\nOne or both nodes not in graph")
    print(f"All nodes containing 'CUSCO': {[n for n in G_dijkstra.nodes() if 'CUSCO' in str(n).upper()]}")
    print(f"All nodes containing 'PAUCART': {[n for n in G_dijkstra.nodes() if 'PAUCART' in str(n).upper()]}")
