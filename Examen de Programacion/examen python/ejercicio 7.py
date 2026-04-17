# Ejercicio 7: Filtrado de Números Primos

def primo(numero):
	if numero < 2:
		return False

	for divisor in range(2, numero):
		if numero % divisor == 0:
			return False

	return True


def obtener_primos(lista_numeros):
	primos = []

	for numero in lista_numeros:
		if primo(numero):
			primos.append(numero)

	return primos

lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
print("Resultados Ejercicio 7 - Primos:", obtener_primos(lista_numeros))