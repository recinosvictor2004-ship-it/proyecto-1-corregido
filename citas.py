from datetime import datetime

from persistencia import load_data, save_data, CITAS_FILE, get_next_id
from clientes import buscar_cliente_por_documento
from instructores import obtener_instructor_por_id
from vehiculos import obtener_vehiculo_por_id


def _validar_fecha(fecha_str):
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def _validar_hora(hora_str):
    try:
        datetime.strptime(hora_str, "%H:%M")
        return True
    except ValueError:
        return False


def programar_cita():
    citas = load_data(CITAS_FILE)
    print("\n--- Programar Cita ---")

    doc = input("Documento del cliente: ").strip()
    cliente = buscar_cliente_por_documento(doc)
    if not cliente:
        print("Cliente no encontrado.")
        return

    try:
        id_inst = int(input("ID del instructor: ").strip())
        id_veh = int(input("ID del vehículo: ").strip())
    except ValueError:
        print("ID inválido.")
        return

    instructor = obtener_instructor_por_id(id_inst)
    if not instructor:
        print("Instructor no encontrado.")
        return

    vehiculo = obtener_vehiculo_por_id(id_veh)
    if not vehiculo:
        print("Vehículo no encontrado.")
        return

    if instructor["especialidad"] != cliente["tipo_vehiculo"]:
        print("La especialidad del instructor no coincide con el tipo de vehículo del cliente.")
        return
    if vehiculo["tipo"] != cliente["tipo_vehiculo"]:
        print("El tipo de vehículo no coincide con el tipo de vehículo del cliente.")
        return

    fecha = input("Fecha (YYYY-MM-DD): ").strip()
    if not _validar_fecha(fecha):
        print("Fecha inválida.")
        return

    hora = input("Hora (HH:MM): ").strip()
    if not _validar_hora(hora):
        print("Hora inválida.")
        return

    try:
        duracion = int(input("Duración en minutos: ").strip())
    except ValueError:
        print("Duración inválida.")
        return

    for c in citas:
        if c["fecha"] == fecha and c["hora"] == hora:
            if c["id_instructor"] == id_inst:
                print("El instructor ya tiene una cita en ese horario.")
                return
            if c["id_vehiculo"] == id_veh:
                print("El vehículo ya está asignado en ese horario.")
                return

    nueva = {
        "id": get_next_id(citas),
        "id_cliente": cliente["id"],
        "id_instructor": id_inst,
        "id_vehiculo": id_veh,
        "fecha": fecha,
        "hora": hora,
        "duracion": duracion,
        "asistencia": None,
        "observaciones": ""
    }
    citas.append(nueva)
    save_data(CITAS_FILE, citas)
    print("Cita programada con ID:", nueva["id"])


def listar_citas():
    citas = load_data(CITAS_FILE)
    if not citas:
        print("No hay citas registradas.")
        return

    print("\n1. Ver todas")
    print("2. Filtrar por documento de cliente")
    print("3. Filtrar por fecha")
    op = input("Opción: ").strip()

    filtro_doc = None
    filtro_fecha = None

    if op == "2":
        filtro_doc = input("Documento del cliente: ").strip()
    elif op == "3":
        filtro_fecha = input("Fecha (YYYY-MM-DD): ").strip()

    for c in citas:
        if filtro_fecha and c["fecha"] != filtro_fecha:
            continue
        if filtro_doc:
            cli = buscar_cliente_por_documento(filtro_doc)
            if not cli or cli["id"] != c["id_cliente"]:
                continue

        print(
            f'ID: {c["id"]} | ClienteID: {c["id_cliente"]} | InstrID: {c["id_instructor"]} | '
            f'VehID: {c["id_vehiculo"]} | {c["fecha"]} {c["hora"]} | Dur: {c["duracion"]} | '
            f'Asistencia: {c["asistencia"]} | Obs: {c["observaciones"]}'
        )


def registrar_asistencia():
    citas = load_data(CITAS_FILE)
    if not citas:
        print("No hay citas registradas.")
        return

    try:
        id_cita = int(input("ID de la cita: ").strip())
    except ValueError:
        print("ID inválido.")
        return

    cita = next((c for c in citas if c["id"] == id_cita), None)
    if not cita:
        print("Cita no encontrada.")
        return

    asistio = input("¿Asistió? (s/n): ").strip().lower()
    if asistio not in ("s", "n"):
        print("Valor inválido.")
        return

    cita["asistencia"] = True if asistio == "s" else False
    cita["observaciones"] = input("Observaciones: ").strip()
    save_data(CITAS_FILE, citas)
    print("Asistencia registrada.")


def historial_por_cliente():
    doc = input("Documento del cliente: ").strip()
    cliente = buscar_cliente_por_documento(doc)
    if not cliente:
        print("Cliente no encontrado.")
        return

    citas = load_data(CITAS_FILE)
    historial = [c for c in citas if c["id_cliente"] == cliente["id"]]

    if not historial:
        print("El cliente no tiene prácticas registradas.")
        return

    for c in historial:
        print(
            f'ID Cita: {c["id"]} | Fecha: {c["fecha"]} {c["hora"]} | Dur: {c["duracion"]} | '
            f'Asistencia: {c["asistencia"]} | Obs: {c["observaciones"]}'
        )