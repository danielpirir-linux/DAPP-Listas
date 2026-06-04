#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style
init()
#kxjfkajsdflkasjgd
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)

#Se declaran las listas a usar en ete sech
lista1 = []
lista2 = []
lista3 = []
#for para agregar los datos y después recorrerlos
for indice in range(1,6):
    lista1.append(int(input("Introduce el elemento %d del vector1:" % indice)))
#otros for para la misma función
for indice in range(1,6):
    lista2.append(int(input("Introduce el elemento %d del vector2:" % indice)))
for indice in range(0,5):
    lista3.append(lista1[indice] + lista2[indice])

#Se muestra un mensaje sobre la suma de los vectores
print("La suma de los vectores es:")
#Se recorre la última lista
for numero in lista3:
    print(numero," ",end="")