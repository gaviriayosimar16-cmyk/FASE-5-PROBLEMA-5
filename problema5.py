
# Problema 5 - Fase 5 Evaluación Final POA
# Fundamentos de Programación - 213022
# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

# 1. Matriz con 4 recursos
matriz = [
    ["Ana", 8, 8, 8, 8, 9],
    ["Carlos", 8, 8, 7, 8, 8],
    ["Luisa", 9, 9, 9, 9, 9],
    ["Pedro", 6, 7, 8, 7, 6]
]

# 2. Función que calcula y clasifica
def clasificar_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

# 3. Recorrido de la matriz y salida
print("REPORTE DE HORAS SEMANALES")
print("-" * 40)

for fila in matriz:
    nombre = fila[0]
    horas = fila[1:]

    total, clasificacion = clasificar_jornada(horas)

    print(f"{nombre} - Total: {total} horas - {clasificacion}")
