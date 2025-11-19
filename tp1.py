# TP1 - Introducción a Python con Menús
# Compatible con Google Colab

import math

# ------------------------------
# PARTE A — Hola Mundo y Variables
# ------------------------------
def parte_a():
    while True:
        print("\n--- PARTE A: Hola Mundo y Variables ---")
        print("1) Imprimir 'Hola Python'")
        print("2) Declarar variables de distintos tipos")
        print("3) Mostrar tipo de variables usando type()")
        print("4) Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("Hola Python")

        elif opcion == "2":
            nombre = "Juan"
            edad = 17
            altura = 1.75
            es_estudiante = True
            nada = None

            print("Variables declaradas:")
            print(nombre, edad, altura, es_estudiante, nada)

        elif opcion == "3":
            nombre = "Juan"
            edad = 17
            altura = 1.75
            es_estudiante = True
            nada = None

            print(type(nombre))
            print(type(edad))
            print(type(altura))
            print(type(es_estudiante))
            print(type(nada))

        elif opcion == "4":
            break
        else:
            print("Opción inválida.")

# ------------------------------
# PARTE B — Control de Flujo
# ------------------------------
def parte_b():
    while True:
        print("\n--- PARTE B: Control de Flujo ---")
        print("1) Determinar si un número es par o impar")
        print("2) Clasificar edad (niño, adolescente, adulto)")
        print("3) Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            num = int(input("Ingrese un número: "))
            if num % 2 == 0:
                print("El número es par.")
            else:
                print("El número es impar.")

        elif opcion == "2":
            edad = int(input("Ingrese edad: "))
            if 0 <= edad <= 11:
                print("Niño")
            elif 12 <= edad <= 17:
                print("Adolescente")
            elif edad >= 18:
                print("Adulto")
            else:
                print("Edad inválida.")

        elif opcion == "3":
            break
        else:
            print("Opción inválida.")

# ------------------------------
# PARTE C — Funciones
# ------------------------------
def area_circulo(r):
    return math.pi * r**2

def suma_lista(lista):
    return sum(lista)

def parte_c():
    while True:
        print("\n--- PARTE C: Funciones ---")
        print("1) Calcular área de un círculo")
        print("2) Sumar elementos de una lista")
        print("3) Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            r = float(input("Ingrese el radio: "))
            print("Área:", area_circulo(r))

        elif opcion == "2":
            lista = input("Ingrese números separados por comas: ").split(',')
            lista = [float(x) for x in lista]
            print("Suma:", suma_lista(lista))

        elif opcion == "3":
            break
        else:
            print("Opción inválida.")

# ------------------------------
# PARTE D — Estructuras de Datos
# ------------------------------
def parte_d():
    while True:
        print("\n--- PARTE D: Estructuras de Datos ---")
        print("1) Lista de lenguajes de programación")
        print("2) Diccionario de usuario")
        print("3) Volver al menú principal")
        opcion = input("Seleccione opción: ")

        if opcion == "1":
            lenguajes = ["Python", "JavaScript", "Java", "C++"]
            print("Lenguajes:")
            for lang in lenguajes:
                print("-", lang)

        elif opcion == "2":
            usuario = {
                "nombre": "Ana",
                "edad": 20,
                "email": "ana@mail.com"
            }
            print(usuario)

        elif opcion == "3":
            break
        else:
            print("Opción inválida.")

# ------------------------------
# PARTE E — Clases y POO
# ------------------------------
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

def parte_e():
    while True:
        print("\n--- PARTE E: Clases y POO ---")
        print("1) Crear Persona y saludar")
        print("2) Volver al menú principal")
        opcion = input("Seleccione opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            p = Persona(nombre, edad)
            p.saludar()

        elif opcion == "2":
            break
        else:
            print("Opción inválida.")

# ------------------------------
# MENÚ PRINCIPAL
# ------------------------------
def menu_principal():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("A) Parte A — Hola Mundo y Variables")
        print("B) Parte B — Control de Flujo")
        print("C) Parte C — Funciones")
        print("D) Parte D — Estructuras de Datos")
        print("E) Parte E — Clases y POO")
        print("S) Salir")
        opcion = input("Seleccione una opción: ").upper()

        if opcion == "A": parte_a()
        elif opcion == "B": parte_b()
        elif opcion == "C": parte_c()
        elif opcion == "D": parte_d()
        elif opcion == "E": parte_e()
        elif opcion == "S":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

menu_principal()
