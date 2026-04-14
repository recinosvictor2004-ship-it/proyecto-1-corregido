import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

CLIENTES_FILE = os.path.join(DATA_DIR, "clientes.json")
INSTRUCTORES_FILE = os.path.join(DATA_DIR, "instructores.json")
VEHICULOS_FILE = os.path.join(DATA_DIR, "vehiculos.json")
CITAS_FILE = os.path.join(DATA_DIR, "citas.json")
EVALUACIONES_FILE = os.path.join(DATA_DIR, "evaluaciones.json")


def asegurar_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def load_data(filename):
    asegurar_data_dir()
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(filename, data):
    asegurar_data_dir()
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get_next_id(items):
    if not items:
        return 1
    return max(item["id"] for item in items) + 1
