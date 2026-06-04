#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)
lista1 = []
lista2 = []

#Recorre la lista y lee cada letra
for indice in range(1,6):
    lista1.append(input("DADME LA CADENA %d:" % indice))

#copar lista 1 en lista 2
lista2 = lista1[::-1]

#recorrer vector 2
for cadena in lista2:
    print(cadena)