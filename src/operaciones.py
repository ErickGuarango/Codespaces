# src/operaciones.py

def suma(a, b):
    # Falta anotación de tipo en parámetros y en el retorno
    return a + b

def division(a: float, b: float) -> float:
    if b == 0:
        return None  # Comportamiento mal diseñado: debería lanzar excepción
    return a / b