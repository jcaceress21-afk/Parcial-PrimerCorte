def calcular_descuento(precio, descuento=10):
    return precio - (precio * descuento / 100)

total = 0

for i in range(3):
    precio = float(input("Ingrese el precio del producto: "))
    desc = input("Ingrese descuento o presione Enter para usar 10%: ")

    if desc == "":
        total += calcular_descuento(precio)      # usa 10% por defecto
    else:
        total += calcular_descuento(precio, float(desc))  # usa el descuento que escriba

print("Total a pagar:", total)