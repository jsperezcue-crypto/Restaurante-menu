menu = [
    ["Hamburguesa Clásica", "Comida rápida", 18000],
    ["Pizza Hawaiana", "Comida rápida", 25000],
    ["Perro Caliente", "Comida rápida", 12000],
    ["Lasaña", "Comida rápida", 22000],
    ["Ensalada César", "Saludable", 15000],
    ["Wrap de Pollo", "Saludable", 21000],
    ["Jugo Natural", "Bebidas", 8000],
    ["Café Americano", "Bebidas", 5000],
    ["Malteada de Chocolate", "Bebidas", 14000],
    ["Cheesecake", "Postres", 16000],
]

CATEGORIA_OBJETIVO = "Comida rápida"
UMBRAL_PRECIO = 20000


def calcular_precio_final(categoria, precio_base):
    """Aplica 15% de descuento a comida rápida cuyo precio supera el umbral."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * 0.85
    return precio_base


def mostrar_menu():
    """Muestra los productos con su número y precio base."""
    print("\nPROMOCIÓN DEL MENÚ")
    for numero, producto in enumerate(menu, start=1):
        print(
            f"{numero}. {producto[0]} "
            f"({producto[1]}) - ${producto[2]:,.0f}"
        )


def seleccionar_pedido():
    """Permite seleccionar productos hasta que el usuario escriba 'fin'."""
    productos_seleccionados = []

    while True:
        seleccion = input(
            "\nSeleccione un número de producto o escriba 'fin': "
        ).strip()

        if seleccion.lower() == "fin":
            break

        try:
            numero = int(seleccion)
            if not 1 <= numero <= len(menu):
                print(f"Seleccione un número del 1 al {len(menu)}.")
                continue

            producto = menu[numero - 1]
            precio_final = calcular_precio_final(producto[1], producto[2])
            productos_seleccionados.append(
                [producto[0], producto[2], precio_final]
            )
            print(
                f"{producto[0]} agregado. "
                f"Precio final: ${precio_final:,.0f}"
            )
        except ValueError:
            print("Entrada inválida. Ingrese un número o 'fin'.")

    return productos_seleccionados


def mostrar_total(pedido):
    """Muestra el pedido y calcula el precio final total."""
    print("\n===== RESUMEN DEL PEDIDO =====")

    if not pedido:
        print("No se seleccionaron productos.")
        return

    total = 0
    for nombre, precio_base, precio_final in pedido:
        print(f"Producto: {nombre}")
        print(f"Precio base: ${precio_base:,.0f}")
        print(f"Precio final: ${precio_final:,.0f}")
        print("-" * 30)
        total += precio_final

    print(f"TOTAL A PAGAR: ${total:,.0f}")


def main():
    mostrar_menu()
    pedido = seleccionar_pedido()
    mostrar_total(pedido)
    input("\nPresione Enter para salir...")


if __name__ == "__main__":
    main()
