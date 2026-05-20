# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    [101, "Fresa", 20, 50],
    [102, "Mora", 60, 40],
    [103, "Uva", 15, 30],
    [104, "Manzana", 80, 70],
    [105, "Banano", 10, 25]
]

print("===== REPORTE DE REABASTECIMIENTO =====\n")

# Recorrer la matriz
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar solo los artículos que necesitan pedido
    if cantidad > 0:
        print(f"Artículo: {nombre}")
        print(f"Stock actual: {stock_actual}")
        print(f"Stock mínimo: {stock_minimo}")
        print(f"Cantidad a pedir: {cantidad}")
        print("----------------------------------")
