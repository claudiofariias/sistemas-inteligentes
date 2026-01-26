# core/tsp_reader.py
# ------------------------------------------------------------------
# Módulo responsável pela leitura e interpretação de instâncias do TSPLIB.
# ------------------------------------------------------------------

import os


def read_tsp(file_path):
    cities = []
    reading_coords = False

    try:
        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip()

                if line == "NODE_COORD_SECTION":
                    reading_coords = True
                    continue

                if line == "EOF":
                    break

                if reading_coords:
                    parts = line.split()
                    if len(parts) >= 3:
                        city_id = int(parts[0])
                        x = float(parts[1])
                        y = float(parts[2])

                        cities.append({
                            'id': city_id,
                            'x': x,
                            'y': y
                        })

    except FileNotFoundError:
        print(f"[ERRO] Arquivo não encontrado: {file_path}")
        return []
    except Exception as e:
        print(f"[ERRO] Falha ao ler {file_path}: {e}")
        return []

    return cities
