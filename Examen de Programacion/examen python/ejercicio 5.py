# Ejercicio 5: Contador de Vocales

def contar_vocales(texto):
	vocales = ("a", "e", "i", "o", "u")
	contador = 0

	for caracter in texto.lower():
		if caracter in vocales:
			contador += 1

	return contador

texto = "Hola mundo, esto es un exameeeeeen aeiou"
print("Resultado del Ejercicio 5 - Vocales:", contar_vocales(texto))