# Ejercicio 10: Validar contraseñas

def validar_contraseña(contraseña):
	if len(contraseña) <= 8:
		return False

	tiene_numero = False
	tiene_mayuscula = False

	for caracter in contraseña:
		if caracter.isdigit():
			tiene_numero = True
		if caracter.isupper():
			tiene_mayuscula = True

	if tiene_numero and tiene_mayuscula:
		return True
	else:
		return False

print("Resultados Ejercicio 10 - Contraseña segura:", validar_contraseña("Clave12345"))
