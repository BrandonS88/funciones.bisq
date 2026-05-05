# e2bisq
# Funciones en python

import pyfiglet
from colorama import init, Fore, Back,Style

init()
titulo = pyfiglet.figlet_format("subbu")
print(Fore.LIGHTWHITE_EX + titulo + Style.RESET_ALL)


def saludar_persona (nombre):
    print("hola " + nombre)
    return

saludar_persona("pepe")
saludar_persona("carlos")