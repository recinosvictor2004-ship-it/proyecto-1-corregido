from persistencia import load_data, save_data, INSTRUCTORES_FILE, get_next_id


def registrar_instructor():
    instructores = load_data(INSTRUCTORES_FILE)
    nombre = input("Nombre del instructor: ").strip()
    esp = input("Especialidad (moto/carro): ").strip().lower()

    if esp not in ("moto", "carro"):
        print("Especialidad inválida.")
        return

    nuevo = {
        "id": get_next_id(instructores),
        "nombre": nombre,
        "especialidad": esp
    }
    instructores.append(nuevo)
    save_data(INSTRUCTORES_FILE, instructores)
    print("Instructor registrado con ID:", nuevo["id"])


def listar_instructores():
    instructores = load_data(INSTRUCTORES_FILE)
    if not instructores:
        print("No hay instructores registrados.")
        return
    for i in instructores:
        print(f'ID: {i["id"]} | Nombre: {i["nombre"]} | Esp: {i["especialidad"]}')


def obtener_instructor_por_id(id_instructor):
    instructores = load_data(INSTRUCTORES_FILE)
    for i in instructores:
        if i["id"] == id_instructor:
            return i
    return None