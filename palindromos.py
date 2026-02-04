def isPalindrome(input_str: str) -> bool:
    texto = input_str.lower()
    return texto == texto[::-1]


def obtener_texto_valido():
    while True:
        entrada = input("Ingresa una palabra o frase (solo letras): ")
    
        if not entrada:
            print("Error: No ingresaste nada. Intenta de nuevo.\n")
            continue
        texto_sin_espacios = entrada.replace(" ", "")
        
        if not texto_sin_espacios:
            print("Error: Solo ingresaste espacios. Intenta de nuevo.\n")
            continue
        
        if any(char.isdigit() for char in entrada):
            print("Error: No se permiten numeros. Intenta de nuevo.\n")
            continue
        
        if not texto_sin_espacios.isalpha():
            print("Error: Solo se permiten letras (sin simbolos ni caracteres especiales). Intenta de nuevo.\n")
            continue
        
        return texto_sin_espacios


def main():
    print("=" * 50)
    print("VERIFICADOR DE PALINDROMOS")
    print("=" * 50)
    
    # Opcion 1: Ejemplos
    print("\n" + "=" * 50)
    print("Ejemplos:")
    print("=" * 50)
    
    ejemplos = [
        ("aabaa", True),
        ("abac", False)
    ]
    
    for texto, esperado in ejemplos:
        resultado = isPalindrome(texto)
        if resultado:
            print(f"   → '{texto}' invertido es '{texto[::-1]}' (Son iguales)")
        else:
            print(f"   → '{texto}' invertido es '{texto[::-1]}' (Son diferentes)")
        print()
    
    # Opcion 2: Entrada del usuario
    print("=" * 50)
    print("Prueba:")
    print("=" * 50)
    texto_usuario = obtener_texto_valido()
    resultado_usuario = isPalindrome(texto_usuario)
    
    print(f"\n{'=' * 50}")
    print(f"Palabra ingresada: {texto_usuario}")
    print(f"Palabra invertida: {texto_usuario[::-1]}")
    
    if resultado_usuario:
        print(f" Resultado: isPalindrome(\"{texto_usuario}\") = True")
        print(f"   Es un palindromo.")
    else:
        print(f" Resultado: isPalindrome(\"{texto_usuario}\") = False")
        print(f"   No es un palindromo.")
    
    print("=" * 50)


if __name__ == "__main__":
    main()