# Algoritmo Calculadora de Números - Recursividad

import math

def sumar(a, b):
    if b == 0:
        return a
    else:
        return sumar(a + 1, b - 1)

def restar(a, b):
    if b == 0:
        return a
    else:
        return restar(a - 1, b - 1)

def multiplicar(a, b):
    if b == 0:
        return 0
    else:
        return a + multiplicar(a, b - 1)

def dividir(a, b):
    if b == 0:
        return "Error: no se puede dividir por cero"
    if a < b:
        return 0
    else:
        return 1 + dividir(a - b, b)

def potencia(a, b):
    if b == 0:
        return 1
    else:
        return a * potencia(a, b - 1)

def raiz(a, n):
    if n == 0:
        return "Error: índice no puede ser 0"
    if a < 0:
        return "Error: no se puede sacar raíz de número negativo"
    else:
        return round(a ** (1/n), 4)

def menu():
    while True:
        print("\n=== CALCULADORA RECURSIVA ===")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Potencia")
        print("6. Raíz")
        print("7. Reiniciar")
        print("8. Salir")

        op = input("Seleccione una opción (1-8): ")

        if op == "8":
            print("Saliendo de la calculadora...")
            break

        if op == "7":
            print("Calculadora reiniciada.")
            continue

        try:
            a = int(input("Ingrese el primer número: "))
            b = int(input("Ingrese el segundo número: "))
        except:
            print("Error: ingrese solo números enteros.")
            continue

        if op == "1":
            print("Resultado:", sumar(a, b))
        elif op == "2":
            print("Resultado:", restar(a, b))
        elif op == "3":
            print("Resultado:", multiplicar(a, b))
        elif op == "4":
            print("Resultado:", dividir(a, b))
        elif op == "5":
            print("Resultado:", potencia(a, b))
        elif op == "6":
            print("Resultado:", raiz(a, b))
        else:
            print("Opción no válida.")

menu()