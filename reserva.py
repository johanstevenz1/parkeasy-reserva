reservas = []  # Lista para guardar reservas

def reservar_cupo():
    placa = input("Ingresar la placa del vehículo: ")
    cupo = input("Ingresar número de cupo: ")

    codigo = "R" + str(len(reservas) + 1).zfill(3) # Generar código único
    reserva = {"placa": placa, "cupo": cupo, "codigo": codigo}
    reservas.append(reserva)

    print(f" Reserva realizada. Código asignado: {codigo}")

def mostrar_reservas():
    if len(reservas) == 0:
        print("No hay reservas realizadas todavía.")
    else:
        print("\n Lista de reservas:")
        for r in reservas:
            print(f"Placa: {r['placa']} | Cupo: {r['cupo']} | Código: {r['codigo']}")

# Programa principal
while True:
    print("\n--- Menú Reservas ---")
    print("1. Hacer una reserva")
    print("2. Ver reservas")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        reservar_cupo()
    elif opcion == "2":
        mostrar_reservas()
    elif opcion == "3":
        print("Cerrando el sistema de reservas")
        break
    else:
        print("Opción inválida")
