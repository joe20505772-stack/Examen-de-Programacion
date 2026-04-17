# Ejercicio 8: Frecuencia de Palabras

def frecuencia_palabras(frase):
	palabras = frase.lower().split()
	frecuencias = {}

	for palabra in palabras:
		if palabra in frecuencias:
			frecuencias[palabra] += 1
		else:
			frecuencias[palabra] = 1

	return frecuencias

frase = "Hola hola mundo mundo mundo python vamos a contar la frecuencia de palabras en esta frase"
print("Resultados Ejercicio 8 - Frecuencias:", frecuencia_palabras(frase))

