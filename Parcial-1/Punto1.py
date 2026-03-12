def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def contar_primos(n):
    primos = []
    for i in range(2, n + 1):
        if es_primo(i):
            primos.append(i)
    return primos
def main():
    numero = int(input("Ingrese un número entero positivo: "))
    primos_encontrados = contar_primos(numero)
    print(f"Números primos menores o iguales a {numero}: {primos_encontrados}")
    print(f"Cantidad de números primos encontrados: {len(primos_encontrados)}")
if __name__ == "__main__":
    main()
