# core/tsp_reader.py

def read_tsp(file_path):
    """
    Lê um arquivo TSPLIB (.tsp) e retorna uma lista de cidades.
    Cada cidade é representada como um dicionário:
    { 'id': int, 'x': float, 'y': float }
    """
    cities = []
    reading_coords = False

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
                city_id = int(parts[0])
                x = float(parts[1])
                y = float(parts[2])

                cities.append({
                    'id': city_id,
                    'x': x,
                    'y': y
                })

    return cities
