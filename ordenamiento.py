def integersSort(input_array: list) -> list:
    arr = input_array.copy()
    n = len(arr)
    
    # Algoritmo Bubble Sort
    for i in range(n):
        hubo_intercambio = False
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                hubo_intercambio = True
        
        if not hubo_intercambio:
            break
    
    return arr


def validar_numero_entero(texto):
    texto = texto.strip()
    
    if not texto:
        return False, "Está vacío"
    
    if '.' in texto:
        return False, "No se permiten decimales"
    
    if texto.startswith('-'):
        if len(texto) == 1:
            return False, "Solo tiene el signo negativo"
        if not texto[1:].isdigit():
            return False, "Contiene caracteres no validos"
    else:
        if not texto.isdigit():
            return False, "Contiene caracteres no validos"
    
    return True, int(texto)


def obtener_lista_valida():
    print("\nIngresa los numeros uno por uno.")
    print("Cuando termines, escribe 'fin' para continuar.\n")
    
    numeros = []
    
    while True:
        entrada = input(f"Numero {len(numeros) + 1} (o 'fin' para terminar): ")

        if entrada.strip().lower() == 'fin':
            if len(numeros) == 0:
                print("Debes ingresar al menos un número.\n")
                continue
            break
    
        es_valido, resultado = validar_numero_entero(entrada)
        
        if es_valido:
            numeros.append(resultado)
            print(f"Numero agregado: {resultado}")
        else:
            print(f"Error: {resultado}. Intenta de nuevo.")
    
    return numeros


def main():
    print("=" * 50)
    print("ORDENADOR DE NUMEROS ENTEROS (Algoritmo Bubble Sort)")
    print("=" * 50)
    
    # Opcion 1: Ejemplo
    print("\n" + "=" * 50)
    print("Ejemplo:")
    print("=" * 50)
    
    ejemplo = [5, -2, 10, 0, 3, -7]
    print(f"Lista original:  {ejemplo}")
    
    resultado_ejemplo = integersSort(ejemplo)
    print(f"Lista ordenada:  {resultado_ejemplo}")
    print(f"\nVerificacion - Lista original sigue igual: {ejemplo}")
    
    # Opcion 2: Entrada del usuario
    print("\n" + "=" * 50)
    print("Prueba:")
    print("=" * 50)
    
    lista_usuario = obtener_lista_valida()
    
    print(f"\n{'=' * 50}")
    print("RESULTADOS:")
    print("=" * 50)
    print(f"Lista original:  {lista_usuario}")
    
    resultado_usuario = integersSort(lista_usuario)
    print(f"Lista ordenada:  {resultado_usuario}")
    
    print(f"\nVerificacion - Lista original: {lista_usuario}")

if __name__ == "__main__":
    main()