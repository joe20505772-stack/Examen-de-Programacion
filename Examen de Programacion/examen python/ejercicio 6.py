# Ejercicio 6: Gestión de Inventario

inventario = {
	"manzanas": 10,
	"peras": 5,
	"naranjas": 8,
}


def agregar_stock(inventario, producto, cantidad):
	if producto in inventario:
		inventario[producto] += cantidad
	else:
		inventario[producto] = cantidad


def vender_producto(inventario, producto, cantidad):
	if producto in inventario:
		if inventario[producto] >= cantidad:
			inventario[producto] -= cantidad
			return True
		else:
			return False
	else:
		return False
agregar_stock(inventario, "manzanas", 5)
agregar_stock(inventario, "uvas", 12)
exito_venta = vender_producto(inventario, "peras", 3)
print("Resultados Ejercicio 6 - Inventario:", inventario)
print("Resultados Ejercicio 6 - Venta exitosa:", exito_venta)