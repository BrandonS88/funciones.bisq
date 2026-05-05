# e5bisq
# Funciones en python

import pyfiglet
from colorama import init, Fore, Back,Style

init()
titulo = pyfiglet.figlet_format("subbu")
print(Fore.LIGHTWHITE_EX + titulo + Style.RESET_ALL)

def circle_area(radius):
    pi = 3.1415
    return pi*radius**2

def cilinder_volume(radius, high):

    return circle_area(radius)*high

print(cilinder_volume(3,5))