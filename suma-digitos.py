def digitsSum(input_int: int) -> int:
    suma = sum(int(digito) for digito in str(input_int))
    return suma

def obtener_numero_valido():
    while True:
        entrada = input("Ingresa un número entero positivo: ")
        
        if not entrada:
            print("Error: No ingresaste nada. Intenta de nuevo.\n")
            continue
        
        if '.' in entrada:
            print("Error: No se permiten numeros decimales. Intenta de nuevo.\n")
            continue
        
        if entrada.startswith('-'):
            print("Error: No se permiten numeros negativos. Intenta de nuevo.\n")
            continue
        
        if not entrada.isdigit():
            print("Error: Solo se permiten numeros enteros (sin letras ni simbolos). Intenta de nuevo.\n")
            continue
        
        return int(entrada)


def main():
    print("=" * 50)
    print("CALCULADORA DE SUMA DE DiGITOS")
    print("=" * 50)
    
    # Opcion 1: Ejemplo
    print("\n EJEMPLO:")
    ejemplo = 999
    resultado_ejemplo = digitsSum(ejemplo)
    print(f"   Numero: {ejemplo}")
    print(f"   Suma de digitos: {resultado_ejemplo}")
    print(f"   (9 + 9 + 9 = {resultado_ejemplo})")
    
    # Opcion 2: Entrada del usuario
    print("\n" + "=" * 50)
    print("Prueba:")
    numero_usuario = obtener_numero_valido()
    resultado_usuario = digitsSum(numero_usuario)
    
    digitos = " + ".join(str(numero_usuario))
    print(f"\n Numero ingresado: {numero_usuario}")
    print(f"   Suma de digitos: {resultado_usuario}")
    print(f"   ({digitos} = {resultado_usuario})")
    print("=" * 50)

if __name__ == "__main__":
    main()