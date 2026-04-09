from persistencia import load_data, save_data, VEHICULOS_FILE, get_next_id


def registrar_vehiculo():
    vehiculos = load_data(VEHICULOS_FILE)
    tipo = input("Tipo de vehículo (moto/carro): ").strip().lower()
    if tipo not in ("moto", "carro"):
        print("Tipo inválido.")
        return

    placa = input("Placa: ").strip().upper()
    if any(v["placa"] == placa for v in vehiculos):
        print("Error: ya existe un vehículo con esa placa.")
        return

    nuevo = {
        "id": get_next_id(vehiculos),
        "tipo": tipo,
        "placa": placa,
        "disponible": True
    }
    vehiculos.append(nuevo)
    save_data(VEHICULOS_FILE, vehiculos)
    print("Vehículo registrado con ID:", nuevo["id"])


def listar_vehiculos():
    vehiculos = load_data(VEHICULOS_FILE)
    if not vehiculos:
        print("No hay vehículos registrados.")
        return
    for v in vehiculos:
        disp = "Sí" if v["disponible"] else "No"
        print(f'ID: {v["id"]} | Tipo: {v["tipo"]} | Placa: {v["placa"]} | Disponible: {disp}')


def obtener_vehiculo_por_id(id_vehiculo):
    vehiculos = load_data(VEHICULOS_FILE)
    for v in vehiculos:
        if v["id"] == id_vehiculo:
            return v
    return None