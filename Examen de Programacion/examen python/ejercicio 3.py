# Ejercicio 3: Registro de Edades en Diccionario

edades = {
	"Ana": 17,
	"Luis": 20,
	"Maria": 18,
	"Pedro": 15,
}

print("Resultado del Ejercicio 3 - Mayores de edad:")
for nombre, edad in edades.items():
	if edad >= 18:
		print(nombre, "tiene", edad, "años y es mayor de edad")
