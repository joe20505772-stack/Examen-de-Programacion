# Ejercicio 9: Ordenamiento de Tuplas

def segundo_elemento(tupla):
	return tupla[1]

lista_tuplas = [("A", 5), ("B", 2), ("C", 9), ("D", 1)]
lista_ordenada = sorted(lista_tuplas, key=segundo_elemento)
print("Resultados Ejercicio 9 - Ordenadas:", lista_ordenada)
