# funciones.py

def consultar_saldo(saldo):
    print(f"Tu saldo actual es: ${saldo}")
    return saldo

def depositar_dinero(saldo):
    try:
        monto = float(input("Ingresa el monto a depositar: "))
        if monto > 0:
            saldo += monto
            print(f"Depósito exitoso. Tu nuevo saldo es: ${saldo}")
        else:
            print("El monto a depositar debe ser mayor a cero.")
    except ValueError:
        print("Entrada no válida. Por favor, ingresa un número.")
    return saldo

def retirar_dinero(saldo):
    try:
        monto = float(input("Ingresa el monto a retirar: "))
        if monto > 0:
            if saldo >= monto:
                saldo -= monto
                print(f"Retiro exitoso. Tu nuevo saldo es: ${saldo}")
            else:
                print("Fondos insuficientes.")
        else:
            print("El monto a retirar debe ser mayor a cero.")
    except ValueError:
        print("Entrada no válida. Por favor, ingresa un número.")
    return saldo

def clave_primera_vez():
    clave = input("Crea tu clave de acceso: ")
    print("Clave registrada exitosamente.")
    return clave
