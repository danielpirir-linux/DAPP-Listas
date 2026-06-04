#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("DANIEL ALFONS>O IV")
print(Fore.RED + titulo + Style.RESET_ALL)
#Se importa una nueva librería random
import random
lista = []
#se corre la lista ordenada
for indice in range(1,11):
    lista.append(random.randint(1,10))
#se ordena la lista que anteriormente se llenó
lista.sort()

#y se recorre la lista ordenada
for numero in lista:
    print(numero," ",end="")