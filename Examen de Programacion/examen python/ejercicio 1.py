# Ejercicio 1: Verificador de Números Pares e Impares

def verificar_par_impar(numero):
	if numero % 2 == 0:
		return "Par"
	else:
		return "Impar"

print("Resultado del Ejercicio 1 -", verificar_par_impar(7))