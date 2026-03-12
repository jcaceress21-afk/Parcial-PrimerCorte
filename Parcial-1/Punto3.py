def analizar_texto(*args, **kwargs):
    texto = " ".join(args)

    if kwargs.get("contar_vocales"):
        print("Vocales:", sum(1 for c in texto.lower() if c in "aeiou"))

    if kwargs.get("contar_palabras"):
        print("Palabras:", len(texto.split()))


t1 = input("Ingrese el primer texto: ")
t2 = input("Ingrese el segundo texto: ")

opcion = input("¿Qué desea contar? (v/p/ambos): ").lower()

if opcion == "v":
    analizar_texto(t1, t2, contar_vocales=True)
elif opcion == "p":
    analizar_texto(t1, t2, contar_palabras=True)
elif opcion == "ambos":
    analizar_texto(t1, t2, contar_vocales=True, contar_palabras=True)