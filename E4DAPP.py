#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)

#Se declara la lista
lista = []
#Se solicitan los datos
numero = int(input("Introduce un número en la lista:"))
while numero>=0:
    lista.append(numero)
    numero = int(input("Introduce un número en la lista:"))

#Se recorre la lista ordenada con los datos obtenidos
for numero in lista:
    print(numero," ",end="")