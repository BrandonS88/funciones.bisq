# e1bisq
# Funciones en python

import pyfiglet
from colorama import init, Fore, Back,Style

init()
titulo = pyfiglet.figlet_format("subbu")
print(Fore.LIGHTWHITE_EX + titulo + Style.RESET_ALL)

def saludo():
    print("!Holaaaa amiga¡")

saludo()
saludo()