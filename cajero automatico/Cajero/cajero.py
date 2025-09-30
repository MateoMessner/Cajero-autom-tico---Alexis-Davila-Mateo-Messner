# cajero.py

import funciones

# Saldo inicial
saldo_cuenta = 1000

# Clave inicial
clave_usuario = funciones.clave_primera_vez()

# Ciclo principal del cajero
while True:
    print("\n--- Cajero Automático ---")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir")

    opcion = input("Selecciona una opción (1-4): ")

    if opcion == "1":
        funciones.consultar_saldo(saldo_cuenta)

    elif opcion == "2":
        saldo_cuenta = funciones.depositar_dinero(saldo_cuenta)

    elif opcion == "3":
        saldo_cuenta = funciones.retirar_dinero(saldo_cuenta)

    elif opcion == "4":
        print("Gracias por usar el cajero automático. ¡Adiós!")
        break

    else:
        print("Opción no válida. Por favor, selecciona un número del 1 al 4.")
