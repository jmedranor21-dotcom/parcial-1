def promedio_notas(estudiantes):
    total = sum(est["nota"] for est in estudiantes)
    return total / len(estudiantes)

def mejor_estudiante(estudiantes):
    mejor = max(estudiantes, key=lambda x: x["nota"])
    return mejor["nombre"], mejor["nota"]

def peor_estudiante(estudiantes):
    peor = min(estudiantes, key=lambda x: x["nota"])
    return peor["nombre"], peor["nota"]


# Lista donde se guardarán los estudiantes
estudiantes = []

# Ingreso de datos
while True:
    nombre = input("Ingrese el nombre del estudiante (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        break

    nota = float(input("Ingrese la nota del estudiante: "))
    
    estudiante = {
        "nombre": nombre,
        "nota": nota
    }
    
    estudiantes.append(estudiante)


# Reporte final
if len(estudiantes) > 0:
    promedio = promedio_notas(estudiantes)
    mejor_nombre, mejor_nota = mejor_estudiante(estudiantes)
    peor_nombre, peor_nota = peor_estudiante(estudiantes)

    print("\n--- REPORTE FINAL ---")
    print("Número de estudiantes:", len(estudiantes))
    print("Promedio de notas:", promedio)
    print("Mejor estudiante:", mejor_nombre, "-", mejor_nota)
    print("Peor estudiante:", peor_nombre, "-", peor_nota)

else:
    print("No se ingresaron estudiantes.")