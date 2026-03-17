print("Programa para detectar si una cadena es un palindromo o no")
cadena = input("Ingrese una cadena: ")
# Eliminar espacios y convertir a minúsculas para una comparación precisa
cadena = cadena.replace(" ", "").lower()



# Verificar si la cadena es igual a su reverso
if cadena == cadena[::-1]:
    print("La cadena es un palíndromo.")
    print(cadena[::-1])
else:
    print("La cadena no es un palíndromo.")  
    varMod = cadena[:-2][::-1]
    print(varMod)

print("Hago cambios desde ramaDaniel")
