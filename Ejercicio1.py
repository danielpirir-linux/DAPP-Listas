#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)
import random
lista_numeros = []

#for recorre la lista
for indice in range(1,11):
    lista_numeros.append(random.randint(1,10))

#otro for que recorre el resultado del anterior
for numero in lista_numeros:
    print(numero, " ", numero ** 2, " ", numero ** 3)