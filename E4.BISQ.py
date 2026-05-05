# e4bisq
# Funciones en python

import pyfiglet
from colorama import init, Fore, Back,Style

init()
titulo = pyfiglet.figlet_format("subbu")
print(Fore.LIGHTWHITE_EX + titulo + Style.RESET_ALL)


def invoice(amount, vat=21):
    return amount + amount*vat/100

print(invoice(1000,10))
print(invoice(1000))