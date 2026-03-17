#Componentes Basicos
# Ramificación
# Bucles


# Juego Fizz Buzz

print("Ingrese un número del 1 - 20: ")
number = int(input())

contador = number

while 1 <= contador <= 20:
    if contador % 3 == 0 and contador % 5 == 0:
        print("FizzBuzz")
    elif contador % 3 == 0:
        print("Fizz")
    elif contador % 5 == 0:
        print("Buzz")
    else:
        print(contador)
    
    contador += 1

# Apuntes de clase