from persistencia import load_data, save_data, CLIENTES_FILE, get_next_id


def registrar_cliente():
    clientes = load_data(CLIENTES_FILE)
    nombre = input("Nombre del cliente: ").strip()
    documento = input("Documento (único): ").strip()
    tipo = input("Tipo de vehículo (moto/carro): ").strip().lower()

    if tipo not in ("moto", "carro"):
        print("Tipo de vehículo inválido.")
        return

    if any(c["documento"] == documento for c in clientes):
        print("Error: ya existe un cliente con ese documento.")
        return

    nuevo = {
        "id": get_next_id(clientes),
        "nombre": nombre,
        "documento": documento,
        "tipo_vehiculo": tipo
    }
    clientes.append(nuevo)
    save_data(CLIENTES_FILE, clientes)
    print("Cliente registrado con ID:", nuevo["id"])


def listar_clientes():
    clientes = load_data(CLIENTES_FILE)
    if not clientes:
        print("No hay clientes registrados.")
        return
    for c in clientes:
        print(f'ID: {c["id"]} | Nombre: {c["nombre"]} | Doc: {c["documento"]} | Tipo: {c["tipo_vehiculo"]}')


def buscar_cliente_por_documento(documento):
    clientes = load_data(CLIENTES_FILE)
    for c in clientes:
        if c["documento"] == documento:
            return c
    return None