from clientes import registrar_cliente, listar_clientes
from instructores import registrar_instructor, listar_instructores
from vehiculos import registrar_vehiculo, listar_vehiculos
from citas import programar_cita, listar_citas, registrar_asistencia, historial_por_cliente
from evaluacion import registrar_evaluacion, consultar_por_estudiante, promedio_general


def main_menu():
    while True:
        print("\n=== ACADEMIA DRIVESAFE ===")
        print("1. Registrar cliente")
        print("2. Listar clientes")
        print("3. Registrar instructor")
        print("4. Listar instructores")
        print("5. Registrar vehículo")
        print("6. Listar vehículos")
        print("7. Programar cita")
        print("8. Consultar citas")
        print("9. Registrar asistencia")
        print("10. Historial de cliente")
        print("11. Registrar evaluación")
        print("12. Consultar por estudiante")
        print("13. Promedio general")
        print("0. Salir")

        op = input("Opción: ").strip()

        if op == "1":
            registrar_cliente()
        elif op == "2":
            listar_clientes()
        elif op == "3":
            registrar_instructor()
        elif op == "4":
            listar_instructores()
        elif op == "5":
            registrar_vehiculo()
        elif op == "6":
            listar_vehiculos()
        elif op == "7":
            programar_cita()
        elif op == "8":
            listar_citas()
        elif op == "9":
            registrar_asistencia()
        elif op == "10":
            historial_por_cliente()
        elif op == "11":
            registrar_evaluacion()
        elif op == "12":
            consultar_por_estudiante()
        elif op == "13":
            promedio_general()
        elif op == "0":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main_menu()