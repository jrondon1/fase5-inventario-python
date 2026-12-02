"""
Nombre del estudiante: Jade Rondon
Grupo: 213022_68
Programa: Ingeniería Multimedia
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA

Problema 3: Herramienta de control de inventario para determinar qué artículos
necesitan ser reabastecidos a partir de su stock actual y stock mínimo requerido.
"""

# Matriz de inventario: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["ART-001", "Teclado mecánico USB", 8, 15],
    ["ART-002", "Mouse inalámbrico", 25, 20],
    ["ART-003", "Monitor LED 24 pulgadas", 4, 10],
    ["ART-004", "Memoria RAM 16GB DDR4", 12, 12],
    ["ART-005", "Disco sólido SSD 500GB", 3, 15],
    ["ART-006", "Audífonos con micrófono", 18, 10],
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.

    Parámetros:
        stock_actual (int): unidades disponibles actualmente en inventario.
        stock_minimo (int): unidades mínimas requeridas en bodega.

    Retorna:
        int: cantidad a solicitar (stock_minimo - stock_actual si falta stock, o 0).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario e imprime el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("--- REPORTE DE REABASTECIMIENTO DE INVENTARIO ---\n")
    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            estado = f"Solicitar {cantidad_pedir} unidades"
        else:
            estado = "Solicitar 0 unidades (Stock suficiente)"

        print(f"[{codigo}] {nombre} -> {estado}")


if __name__ == "__main__":
    generar_reporte_reabastecimiento(INVENTARIO)
    