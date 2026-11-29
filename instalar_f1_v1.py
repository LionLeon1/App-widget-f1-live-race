#!/usr/bin/env python3
"""
Instalador y desempaquetador de F1 Live Widget v1.0.
Lee proyecto_f1_v1.json (o el archivo proyecto_f1*.json más reciente)
y reconstruye toda la estructura del proyecto Android lista para compilar con Gradle.
"""

import glob
import json
import os
import sys


def encontrar_json():
    candidatos = sorted(glob.glob("proyecto_f1*.json"), reverse=True)
    if candidatos:
        return candidatos[0]
    otros = sorted(glob.glob("*.json"))
    for archivo in otros:
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and ("files" in data or "settings.gradle.kts" in data):
                return archivo
        except Exception:
            continue
    return None


def main():
    destino = sys.argv[1] if len(sys.argv) > 1 else "f1_app"
    ruta_json = encontrar_json()

    if not ruta_json:
        print("ERROR: No se encontró ningún archivo proyecto_f1*.json en la carpeta actual.")
        sys.exit(1)

    print(f"Leyendo proyecto desde: {ruta_json}")
    with open(ruta_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    archivos = data.get("files", data) if isinstance(data, dict) else {}
    if not archivos:
        print("ERROR: El archivo JSON no contiene archivos del proyecto.")
        sys.exit(1)

    os.makedirs(destino, exist_ok=True)
    creados = 0

    for ruta_rel, contenido in archivos.items():
        ruta_final = os.path.normpath(os.path.join(destino, ruta_rel))
        os.makedirs(os.path.dirname(ruta_final), exist_ok=True)
        with open(ruta_final, "w", encoding="utf-8") as out:
            out.write(contenido)
        creados += 1

    print(f"OK: {creados} archivos reconstruidos correctamente en ./{destino}/")


if __name__ == "__main__":
    main()
