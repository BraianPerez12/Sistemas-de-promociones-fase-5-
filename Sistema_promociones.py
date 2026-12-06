
 # ============================================
# SISTEMA DE PROMOCIONES DE UN RESTAURANTE
# ============================================

# Constantes del programa
PORCENTAJE_DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Platos principales"
UMBRAL_PRECIO = 20000


# Matriz de productos
# Estructura: [Nombre, Categoria, Precio base]

menu = [
    ["Hamburguesa", "Platos principales", 25000],
    ["Pizza familiar", "Platos principales", 32000],
    ["Ensalada César", "Entradas", 16000],
    ["Limonada natural", "Bebidas", 7000],
    ["Postre de chocolate", "Postres", 12000],
    ["Pasta Alfredo", "Platos principales", 22000]
]


# ============================================
# FUNCION 1: Validar las condiciones de promocion
# ============================================

def cumple_promocion(producto):
    categoria = producto[1]
    precio_base = producto[2]

    return (
        categoria.strip().lower() == CATEGORIA_OBJETIVO.lower()
        and precio_base > UMBRAL_PRECIO
    )


# ============================================
# FUNCION 2: Calcular el precio final
# ============================================

def calcular_precio_final(producto):

    precio_base = producto[2]

    if cumple_promocion(producto):
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# ============================================
# FUNCION 3: Mostrar informacion de un producto
# ============================================

def mostrar_producto(producto):

    nombre, categoria, precio_base = producto

    precio_final = calcular_precio_final(producto)

    if cumple_promocion(producto):
        estado = "Promocion aplicada"
    else:
        estado = "Sin promocion"

    print(
        f"{nombre:<23}"
        f"${precio_base:>12,.0f}"
        f"${precio_final:>14,.0f}"
        f"  {estado}"
    )


# ============================================
# FUNCION 4: Mostrar el menu completo
# ============================================

def mostrar_menu():

    print("\n" + "=" * 78)
    print("          SISTEMA DE PROMOCIONES DEL RESTAURANTE")
    print("=" * 78)

    print(
        f"{'PRODUCTO':<23}"
        f"{'PRECIO BASE':>13}"
        f"{'PRECIO FINAL':>15}"
        f"  ESTADO"
    )

    print("-" * 78)

    for producto in menu:
        mostrar_producto(producto)

    print("-" * 78)


# ============================================
# FUNCION 5: Mostrar configuracion promocional
# ============================================

def mostrar_configuracion():

    print("\nCONFIGURACION DE LA PROMOCION")
    print(f"Categoria objetivo: {CATEGORIA_OBJETIVO}")
    print(f"Descuento establecido: {PORCENTAJE_DESCUENTO * 100:.0f}%")
    print(f"Umbral de precio: ${UMBRAL_PRECIO:,.0f}")


# ============================================
# FUNCION PRINCIPAL
# ============================================

def ejecutar_programa():

    mostrar_configuracion()
    mostrar_menu()

    print("\nProceso finalizado correctamente.")
    print("Gracias por utilizar el sistema del restaurante.")


# Ejecutar el programa
if __name__ == "__main__":
    ejecutar_programa()