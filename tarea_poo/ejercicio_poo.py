import math

# 1. Clase Coche
class Coche:
    """
    Representa un coche con marca, modelo y año.
    """
    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    def mostrar_detalles(self):
        """
        Imprime los detalles del coche.
        """
        print(f"Coche: {self.marca} {self.modelo}, Año: {self.anio}")


# 2. Clase Libro
class Libro:
    """
    Representa un libro con título, autor y número de páginas.
    """
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def es_largo(self):
        """
        Devuelve True si el libro tiene más de 500 páginas, de lo contrario False.
        """
        return self.paginas > 500


# 3. Clase Persona
class Persona:
    """
    Representa a una persona con nombre y edad.
    """
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        """
        Imprime un saludo con el nombre y la edad de la persona.
        """
        print(f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años.")


# 4. Clase CuentaBancaria
class CuentaBancaria:
    """
    Representa una cuenta bancaria con un saldo.
    """
    def __init__(self, saldo_inicial=0):
        self.saldo = saldo_inicial

    def depositar(self, cantidad):
        """
        Añade una cantidad al saldo de la cuenta.
        """
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Se depositaron ${cantidad}. Saldo actual: ${self.saldo}")
        else:
            print("La cantidad a depositar debe ser positiva.")

    def retirar(self, cantidad):
        """
        Resta una cantidad del saldo si hay fondos suficientes.
        """
        if cantidad > 0 and self.saldo >= cantidad:
            self.saldo -= cantidad
            print(f"Se retiraron ${cantidad}. Saldo actual: ${self.saldo}")
        else:
            print("Fondos insuficientes o cantidad no válida.")


# 5. Clases Animal, Perro y Gato (Herencia)
class Animal:
    """
    Clase base para representar un animal.
    """
    def emitir_sonido(self):
        print("Este animal emite un sonido.")

class Perro(Animal):
    """
    Clase que hereda de Animal y representa a un perro.
    """
    def emitir_sonido(self):
        print("¡Guau! ¡Guau!")

class Gato(Animal):
    """
    Clase que hereda de Animal y representa a un gato.
    """
    def emitir_sonido(self):
        print("¡Miau!")


# 6. Clase Rectangulo
class Rectangulo:
    """
    Representa un rectángulo con ancho y alto.
    """
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        """
        Calcula y devuelve el área del rectángulo.
        """
        return self.ancho * self.alto

    def perimetro(self):
        """
        Calcula y devuelve el perímetro del rectángulo.
        """
        return 2 * (self.ancho + self.alto)


# 7. Clase Estudiante (Herencia de Persona)
class Estudiante(Persona):
    """
    Representa a un estudiante, heredando de Persona y añadiendo una carrera.
    """
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def estudiar(self):
        """
        Imprime un mensaje indicando qué está estudiando el estudiante.
        """
        print(f"{self.nombre} está estudiando {self.carrera}.")


# 8. Clase Circulo
class Circulo:
    """
    Representa un círculo con un radio.
    """
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        """
        Calcula y devuelve el área del círculo.
        """
        return math.pi * (self.radio ** 2)


# 9. Clase Juego
class Juego:
    """
    Representa un juego con título y género.
    """
    def __init__(self, titulo, genero):
        self.titulo = titulo
        self.genero = genero

    def jugar(self):
        """
        Imprime un mensaje indicando que el juego ha comenzado.
        """
        print(f"Has iniciado el juego {self.titulo}.")


# 10. Clase Smartphone
class Smartphone:
    """
    Representa un smartphone con marca, modelo y RAM.
    """
    def __init__(self, marca, modelo, ram):
        self.marca = marca
        self.modelo = modelo
        self.ram = ram

    def encender(self):
        """
        Imprime un mensaje indicando que el smartphone se ha encendido.
        """
        print(f"El {self.marca} {self.modelo} se ha encendido.")


# --- EJEMPLOS DE USO ---
if __name__ == "__main__":
    print("--- 1. Coche ---")
    mi_coche = Coche("Toyota", "Corolla", 2021)
    mi_coche.mostrar_detalles()

    print("\n--- 2. Libro ---")
    libro_corto = Libro("El Principito", "Antoine de Saint-Exupéry", 96)
    libro_largo = Libro("Cien Años de Soledad", "Gabriel García Márquez", 550)
    print(f"¿'El Principito' es largo? {libro_corto.es_largo()}")
    print(f"¿'Cien Años de Soledad' es largo? {libro_largo.es_largo()}")

    print("\n--- 3. Persona ---")
    persona1 = Persona("Ana", 30)
    persona1.saludar()

    print("\n--- 4. Cuenta Bancaria ---")
    mi_cuenta = CuentaBancaria(100)
    mi_cuenta.depositar(50)
    mi_cuenta.retirar(30)
    mi_cuenta.retirar(150)

    print("\n--- 5. Animales ---")
    mi_perro = Perro()
    mi_gato = Gato()
    mi_perro.emitir_sonido()
    mi_gato.emitir_sonido()

    print("\n--- 6. Rectángulo ---")
    rectangulo1 = Rectangulo(10, 5)
    print(f"Área del rectángulo: {rectangulo1.area()}")
    print(f"Perímetro del rectángulo: {rectangulo1.perimetro()}")

    print("\n--- 7. Estudiante ---")
    estudiante1 = Estudiante("Carlos", 22, "Ingeniería de Software")
    estudiante1.saludar()
    estudiante1.estudiar()

    print("\n--- 8. Círculo ---")
    circulo1 = Circulo(7)
    print(f"Área del círculo: {circulo1.area():.2f}")

    print("\n--- 9. Juego ---")
    mi_juego = Juego("The Legend of Zelda", "Aventura")
    mi_juego.jugar()

    print("\n--- 10. Smartphone ---")
    mi_telefono = Smartphone("Samsung", "Galaxy S23", "8GB")
    mi_telefono.encender()
