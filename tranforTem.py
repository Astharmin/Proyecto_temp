import os
import time
import sys


def clear():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def celcius_to_fahrenheit():
    valor = float(input("Valor en Celcius: "))
    Fahrenheit = valor * 1.8 + 32
    print(f" F°: {Fahrenheit:.2f}".center(30, '-'))


def fahrenheit_to_celcius():
    valor = float(input("Valor en Fahrenheit: "))
    Celcius = (valor - 32) / 1.8
    print(f" C°: {Celcius:.2f}".center(30, '-'))


def anim(vueltas, mensaje, mensaje_final):
    for vuelta_actual in range(vueltas):
        for i in range(4):
            sys.stdout.write("\r" + mensaje + " " + ". " * min(i, 3) + "" * max(0, i - 2))
            sys.stdout.flush()
            time.sleep(0.5)
        sys.stdout.write("\r" + mensaje + " ")
        sys.stdout.flush()
    sys.stdout.write("\r" + mensaje_final + " ")
    sys.stdout.flush()


def main():
    print(f'Bienvenido al convertidor de grados de temperatura'.center(50, '-'))
    print("\n*Escribe 1 para pasar de Celcius a Fahrenheit")
    print("*Escribe 2 para pasar de Fahrenheit a Celcius\n")
    op = int(input("Eleccion: "))
    if op == 1:
        clear()
        celcius_to_fahrenheit()
    else:
        clear()
        fahrenheit_to_celcius()


while True:
    main()
    cont = input('quieres tranformar otro valor? (s/n)\n')
    if cont.lower() == 's':
        clear()
        continue
    elif cont.lower() == 'n':
        clear()
        anim(2, 'Saliendo del convertidor de temperatura', '\n mensaje subliminal requerido\n(el que lo lea es gei)')
        break
    else:
        print('valor invalido')