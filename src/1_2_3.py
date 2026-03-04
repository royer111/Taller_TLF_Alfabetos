# EJERCICIO 1 – Autenticación bancaria
import string

# Definimos el alfabeto Σ
SIGMA_EJ1 = set(string.ascii_uppercase + string.ascii_lowercase + string.digits + "@#$")

def validar_contrasena(cadena):
    """
    Regla:
    - No debe ser vacía
    - Todos los caracteres deben pertenecer a Σ
    """
    if len(cadena) == 0:
        return False

    for caracter in cadena:
        if caracter not in SIGMA_EJ1:
            return False

    return True


def pruebas_ejercicio_1():
    print("\n* EJERCICIO 1 – Pruebas")
    pruebas = [
        "AbC12@",
        "Clave#2026",
        "Z9a$X1",
        "",
        "Hola!",
        "123*"
    ]

    for p in pruebas:
        print(f"Contraseña '{p}':", validar_contrasena(p))


# EJERCICIO 2 – Comportamiento atípico

SIGMA_EJ2 = {"V", "D"}

def detectar_dd(cadena):
    """
    Detecta si existe el patrón 'DD' en la cadena
    """
    for i in range(len(cadena) - 1):
        if cadena[i] == "D" and cadena[i + 1] == "D":
            return True
    return False


def pruebas_ejercicio_2():
    print("\n* EJERCICIO 2 – Pruebas")
    pruebas = [
        "VVDVDDV",
        "DD",
        "VDVDV",
        "VVVV",
        "D"
    ]

    for p in pruebas:
        print(f"Cadena '{p}':", detectar_dd(p))



# EJERCICIO 3 – Seguridad corporativa

def calcular_combinaciones(k, n):
    """
    Calcula k^n
    """
    return k ** n


def pruebas_ejercicio_3():
    print("\n* EJERCICIO 3 – Pruebas")

    k = 62  # tamaño del alfabeto
    n = 8   # longitud mínima

    combinaciones = calcular_combinaciones(k, n)
    print(f"Alfabeto (k): {k}")
    print(f"Longitud (n): {n}")
    print(f"Combinaciones posibles: {combinaciones}")


# ================================
# EJECUCIÓN DE TODAS LAS PRUEBAS
# ================================

if __name__ == "__main__":
    pruebas_ejercicio_1()
    pruebas_ejercicio_2()
    pruebas_ejercicio_3()