# src/main.py

from operaciones import suma, division

def main():
    resultados = []
    
    # 1. Uso correcto de suma
    resultados.append(f"suma(2, 3) = {suma(2, 3)}")
    
    # 2. Mezcla int/float en suma para mypy
    resultados.append(f"suma(2.5, 4) = {suma(2.5, 4)}")
    
    # 3. División válida
    resultados.append(f"division(10, 2) = {division(10, 2)}")
    
    # 4. División por cero (comportamiento mal diseñado)
    resultado_cero = division(5, 0)
    resultados.append(f"division(5, 0) = {resultado_cero!r}")
    
    # Mostrar resultados
    for linea in resultados:
        print(linea)

if __name__ == "__main__":
    main()