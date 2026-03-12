estudiantes = []
while True:
    nombre = input("Ingrese el nombre del estudiante (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        break
    
    nota = float(input("Ingrese la nota: "))
    
    estudiantes.append({
        "nombre": nombre,
        "nota": nota
    })

def promedio_notas(lista):
    suma = 0
    for e in lista:
        suma += e["nota"]
    return suma / len(lista)

def mejor_estudiante(lista):
    mejor = lista[0]
    for e in lista:
        if e["nota"] > mejor["nota"]:
            mejor = e
    return mejor

def peor_estudiante(lista):
    peor = lista[0]
    for e in lista:
        if e["nota"] < peor["nota"]:
            peor = e
    return peor
print("\n--- REPORTE FINAL ---")
print("Número de estudiantes:", len(estudiantes))
print("Promedio:", promedio_notas(estudiantes))
mejor = mejor_estudiante(estudiantes)
print("Mejor estudiante:", mejor["nombre"], "-", mejor["nota"])
peor = peor_estudiante(estudiantes)
print("Peor estudiante:", peor["nombre"], "-", peor["nota"])
ordenados = sorted(estudiantes, key=lambda x: x["nota"])
print("\nEstudiantes ordenados por nota:")
for e in ordenados:
    print(e["nombre"], "-", e["nota"])