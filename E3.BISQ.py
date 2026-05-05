# e3bis
# Funciones en python

import pyfiglet
from colorama import init, Fore, Back,Style

init()
titulo = pyfiglet.figlet_format("subbu")
print(Fore.LIGHTWHITE_EX + titulo + Style.RESET_ALL)


def factorial(n):
    tmp = 1
    for i in range(n):
        tmp *= i+1
    return tmp

print(factorial(4))
print(factorial(20))