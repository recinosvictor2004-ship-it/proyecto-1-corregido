import json
import os
from persistencia import load_data, save_data, EVALUACIONES_FILE, get_next_id


def cargar_evaluaciones():
    if not os.path.exists(EVALUACIONES_FILE):
        with open(EVALUACIONES_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=2, ensure_ascii=False)

    with open(EVALUACIONES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_evaluaciones(data):
    with open(EVALUACIONES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def registrar_evaluacion():
    evaluaciones = cargar_evaluaciones()

    print("\n--- Registrar Evaluación Práctica ---")
    estudiante = input("Estudiante: ").strip()
    instructor = input("Instructor: ").strip()
    fecha = input("Fecha (YYYY-MM-DD): ").strip()

    try:
        calificacion = float(input("Calificación (0-100): ").strip())
    except ValueError:
        print("Error: la calificación debe ser numérica.")
        return

    if not (0 <= calificacion <= 100):
        print("Error: la calificación debe estar entre 0 y 100.")
        return

    nueva = {
        "estudiante": estudiante,
        "instructor": instructor,
        "fecha": fecha,
        "calificacion": calificacion
    }

    evaluaciones.append(nueva)
    guardar_evaluaciones(evaluaciones)
    print("Evaluación registrada correctamente.")


def consultar_por_estudiante():
    evaluaciones = cargar_evaluaciones()
    nombre = input("Ingrese el nombre del estudiante: ").strip()

    filtradas = [e for e in evaluaciones if e["estudiante"].lower() == nombre.lower()]

    print(f"\nEvaluaciones de {nombre}:")
    if not filtradas:
        print("No hay evaluaciones registradas para este estudiante.")
        return

    for e in filtradas:
        print(f'- {e["fecha"]} | Instructor: {e["instructor"]} | Calificación: {e["calificacion"]}')


def promedio_general():
    evaluaciones = cargar_evaluaciones()

    if not evaluaciones:
        print("No hay evaluaciones registradas para calcular el promedio.")
        return

    promedio = sum(e["calificacion"] for e in evaluaciones) / len(evaluaciones)
    print(f"Promedio general de calificaciones: {promedio:.2f}")





from evaluacion import registrar_evaluacion, consultar_por_estudiante, promedio_general
