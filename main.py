# PROGRAMA: CONTROL DE INVENTARIO
# FUNDAMENTOS DE PROGRAMACION - FASE 5

# Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Matriz con los datos de los articulos
inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Audifonos", 12, 12],
    [105, "Memoria USB", 4, 15]
]


# Mostrar titulo del programa
print("========================================")
print("       SISTEMA DE CONTROL DE INVENTARIO")
print("========================================")

# Recorrer la matriz y calcular el reabastecimiento
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_solicitar = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("----------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_solicitar)

print("----------------------------------------")
print("Proceso de inventario finalizado.")
print("========================================")