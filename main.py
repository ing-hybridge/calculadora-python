# -*- coding: utf-8 -*-
# Menú de calculadora en consola
from sumar import sumar_dos
from resta import restar_dos
from multplicacion import multiplicar_dos
from dividir import dividir_dos
from suma_avanzada import sumar_varios

def pedir_float(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Ingresa un número válido.")

def menu():
    print("\n=== Calculadora ===")
    print("1) Sumar 2 números")
    print("2) Restar 2 números")
    print("3) Multiplicar 2 números")
    print("4) Dividir 2 números")
    print("5) Suma avanzada (N números)")
    print("0) Salir")

def main():
    while True:
        menu()
        opcion = input("Selecciona una opción: ").strip()
        if opcion == "1":
            a = pedir_float("Primer número: ")
            b = pedir_float("Segundo número: ")
            print(f"Resultado: {sumar_dos(a, b)}")
        elif opcion == "2":
            a = pedir_float("Minuendo: ")
            b = pedir_float("Sustraendo: ")
            print(f"Resultado: {restar_dos(a, b)}")
        elif opcion == "3":
            a = pedir_float("Primer número: ")
            b = pedir_float("Segundo número: ")
            print(f"Resultado: {multiplicar_dos(a, b)}")
        elif opcion == "4":
            a = pedir_float("Dividendo: ")
            b = pedir_float("Divisor: ")
            try:
                print(f"Resultado: {dividir_dos(a, b)}")
            except ZeroDivisionError as e:
                print(f"Error: {e}")
        elif opcion == "5":
            n = int(pedir_float("¿Cuántos números vas a sumar? (entero): "))
            numeros = []
            for i in range(1, n+1):
                numeros.append(pedir_float(f"Número #{i}: "))
            print(f"Resultado: {sumar_varios(numeros)}")
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()