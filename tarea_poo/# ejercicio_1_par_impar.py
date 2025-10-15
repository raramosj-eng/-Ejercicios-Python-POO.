# ejercicio_1_par_impar.py

numero = int(input("Introduce un número: "))

if numero % 2 == 0:
    print(f"El número {numero} es PAR.")
else:
    print(f"El número {numero} es IMPAR.")
    
    
    # ejercicio_2_suma_lista.py

numeros = [8, 2, 3, 0, 7]
suma_total = sum(numeros)

print(f"La suma de la lista {numeros} es: {suma_total}")



# ejercicio_3_invertir_cadena.py

def invertir_cadena(texto):
    """Devuelve una cadena invertida."""
    return texto[::-1]

cadena_original = "Alexander"
cadena_invertida = invertir_cadena(cadena_original)

print(f"Cadena original: {cadena_original}")
print(f"Cadena invertida: {cadena_invertida}")



# ejercicio_4_conversion_temperatura.py

celsius = float(input("Introduce la temperatura en grados Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C equivale a {fahrenheit}°F.")



# ejercicio_5_fizzbuzz.py

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
        
        
        
# ejercicio_6_anio_bisiesto.py

anio = int(input("Introduce un año: "))

if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    print(f"El año {anio} es bisiesto.")
else:
    print(f"El año {anio} no es bisiesto.")        
    
    
    # ejercicio_7_numero_mas_grande.py

def encontrar_maximo(lista_numeros):
    """Encuentra el número más grande en una lista."""
    return max(lista_numeros)

numeros = [1, 5, 8, 3, 2]
maximo = encontrar_maximo(numeros)

print(f"El número más grande en la lista {numeros} es: {maximo}")



# ejercicio_8_contar_vocales.py

cadena = input("Introduce una cadena de texto: ")
vocales = "aeiou"
contador = 0

for letra in cadena.lower():
    if letra in vocales:
        contador += 1

print(f"La cantidad de vocales en la cadena es: {contador}")




# ejercicio_9_palindromo.py

cadena = input("Introduce una cadena para verificar si es un palíndromo: ")

# Limpiamos la cadena: quitamos espacios y convertimos a minúsculas
cadena_limpia = cadena.replace(" ", "").lower()

# Comparamos la cadena limpia con su versión invertida
if cadena_limpia == cadena_limpia[::-1]:
    print(f"'{cadena}' es un palíndromo.")
else:
    print(f"'{cadena}' no es un palíndromo.")
    
    
    
    
    # ejercicio_10_factorial.py

def factorial(n):
    """Calcula el factorial de un número."""
    if n < 0:
        return "El factorial no está definido para números negativos."
    elif n == 0:
        return 1
    else:
        resultado = 1
        for i in range(1, n + 1):
            resultado *= i
        return resultado

numero = int(input("Introduce un número para calcular su factorial: "))
print(f"El factorial de {numero} es {factorial(numero)}.")