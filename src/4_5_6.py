# --- Definición de Alfabetos ---
sigma_formulario = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ ")
letras_placa = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeros_placa = "0123456789"
sigma_robot = {'A', 'B', 'C'}

# --- Funciones de Validación ---

def validar_ejercicio_4(w):
    """Valida formularios (Punto 4)"""
    if len(w) == 0:
        return False, "Rechazado: Cadena vacia (epsilon)."
    if not set(w).issubset(sigma_formulario):
        return False, "Rechazado: Contiene simbolos fuera del alfabeto."
    if w.strip() == "":
        return False, "Rechazado: Solo contiene espacios."
    return True, "Aceptado: Entrada valida."

def validar_ejercicio_5(w):
    """Valida placas LLLDDD (Punto 5)"""
    if len(w) != 6:
        return False, "Rechazado: Longitud incorrecta (debe ser 6)."
    for i in range(0, 3):
        if w[i] not in letras_placa:
            return False, f"Rechazado: Error en posicion {i+1} (se esperaba letra)."
    for i in range(3, 6):
        if w[i] not in numeros_placa:
            return False, f"Rechazado: Error en posicion {i+1} (se esperaba numero)."
    return True, "Aceptado: Placa valida."

def validar_ejercicio_6(w):
    """Valida secuencias de robot (Punto 6)"""
    if not w:
        return False, "Rechazado: Secuencia vacia."
    if not set(w).issubset(sigma_robot):
        return False, "Rechazado: Comandos no permitidos."
    if not w.endswith('C'):
        return False, "Rechazado: No termina en 'C'."
    return True, "Aceptado: Secuencia valida."

# --- Bloque de Ejecución Organizada ---
if __name__ == "__main__":
    def ejecutar_pruebas(titulo, funcion, casos):
        print(f"\n{'='*45}\n{titulo}\n{'='*45}")
        for c in casos:
            _, msg = funcion(c)
            print(f"'{c}'".ljust(15) + f" -> {msg}")

    ejecutar_pruebas("PRUEBAS PTO 4: FORMULARIO", validar_ejercicio_4,
                     ['Luna', 'P A N', 'Carlos_Slim', '', '    ', '777'])

    ejecutar_pruebas("PRUEBAS PTO 5: PLACAS (LLLDDD)", validar_ejercicio_5,
                     ['MKR456', 'ZXY001', 'ABC-123', '123ABC', 'GTR89', 'AAAA12'])

    ejecutar_pruebas("PRUEBAS PTO 6: ROBOT (FIN EN C)", validar_ejercicio_6,
                     ['AABC', 'C', 'ABCA', 'BCX', 'BA', ''])