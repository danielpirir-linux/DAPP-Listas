#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)

#Se declaran las listas
nombres = []
edades = []
# Se agregan hasta escrbir *
while True:
    nombre = input("Dime el nombre de un alumno:")
    if nombre != "*":
        nombres.append(nombre)
        edades.append(int(input("Dime su edad:")))
    if nombre == "*": break;

# Calcular la edad máxima
edad_max = max(edades)
# Alumnos mayores
print("Alumnos mayores de edad")
for nombre,edad in zip(nombres,edades):
    if edad >= 18:
        print(nombre)

# Alumnos mayores
print("Alumnos mayores")
for nombre,edad in zip(nombres,edades):
    if edad == edad_max:
        print(nombre)