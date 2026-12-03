# ================================================================
# Nombre del estudiante: JORGE LUIS RICO CUERVO
# Grupo: FUNDAMENTOS DE PROGRAMACIÓN - [213022_972]
# Programa: INGENIERÍA ELECTRÓNICA
# ================================================================
## Problema 5: Calcula el total de horas semanales (lunes a viernes) de 4 recursos
# desde una matriz y clasifica cada jornada como "Sobretiempo" (> 40 horas) o "Horario estándar".
# ================================================================
LIMITE_HORAS_SEMANALES = 40


def calcular_total_horas(horas_diarias):
    total = 0
    for hora in horas_diarias:
        total += hora
    return total


def clasificar_jornada(total_horas):
    if total_horas > LIMITE_HORAS_SEMANALES:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def evaluar_recurso(fila):
    nombre_recurso = fila[0]
    horas_diarias = fila[1:6]
    total_horas = calcular_total_horas(horas_diarias)
    clasificacion = clasificar_jornada(total_horas)
    return nombre_recurso, total_horas, clasificacion


def procesar_matriz(matriz_horas):
    resultados = []
    for fila in matriz_horas:
        nombre_recurso, total_horas, clasificacion = evaluar_recurso(fila)
        resultados.append((nombre_recurso, total_horas, clasificacion))
    return resultados


def mostrar_reporte(resultados):
    print("Nombre del recurso | Total de horas semanales | Clasificación de jornada")
    print("-" * 72)
    for nombre_recurso, total_horas, clasificacion in resultados:
        print(f"{nombre_recurso} | {total_horas} | {clasificacion}")


def main():
    matriz_horas = [
        ["Ana Gómez", 8, 8, 8, 8, 8],
        ["Carlos Pérez", 9, 8.5, 9, 8, 8],
        ["Laura Ruiz", 7.5, 8, 8, 7.5, 7],
        ["Diego Mora", 10, 9, 8, 8, 6],
    ]
    resultados = procesar_matriz(matriz_horas)
    mostrar_reporte(resultados)


if __name__ == "__main__":
    main()
