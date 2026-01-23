# core/tsp_reader.py
# ------------------------------------------------------------------
# Módulo responsável pela leitura e interpretação de instâncias do TSPLIB.
# Converte arquivos de texto (.tsp) em estruturas de dados manipuláveis
# pelos algoritmos de otimização (AG e ACO).
# ------------------------------------------------------------------

import os

def read_tsp(file_path):
    """
    Lê um arquivo no formato padrão TSPLIB (.tsp) e extrai as coordenadas 
    das cidades para uma lista de dicionários.

    O parser ignora os metadados do cabeçalho (NAME, TYPE, DIMENSION)
    e foca apenas na seção NODE_COORD_SECTION.

    Args:
        file_path (str): Caminho relativo ou absoluto para o arquivo .tsp.

    Returns:
        list[dict]: Lista onde cada item representa uma cidade:
                    { 'id': int, 'x': float, 'y': float }
                    Retorna uma lista vazia caso ocorra erro na leitura.
    """
    cities = []
    
    # Flag para controlar o estado da leitura.
    # Inicialmente False para ignorar o cabeçalho de metadados.
    reading_coords = False

    try:
        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip()

                # Detecta o início da seção de dados
                if line == "NODE_COORD_SECTION":
                    reading_coords = True
                    continue

                # Detecta o fim do arquivo (padrão TSPLIB)
                if line == "EOF":
                    break

                # Processa as linhas apenas se estivermos na seção de coordenadas
                if reading_coords:
                    parts = line.split()
                    
                    # Validação básica para garantir que a linha tem ID, X e Y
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
        print(f"[ERRO] Arquivo de instância não encontrado: {file_path}")
        return []
    except Exception as e:
        print(f"[ERRO] Falha inesperada ao ler {file_path}: {e}")
        return []

    return cities