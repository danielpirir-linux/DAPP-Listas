#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)

#declarar lista
notas = []
#se usa un for para meter los datos a la lista
for indice in range(1,6):
    while True:
        nota = int(input("Introduce la nota %d" % indice))
        if nota>=0 and nota<= 100: break
    notas.append(nota)

#se muestran los resultados con otro for
print("Notas: ", end = "")
for nota in notas:
    print(nota, " ", end= "")
print()
print("Nota media: ", sum(notas)/len(notas))
print("Nota maxima: ", max(notas))
print("Nota minima: ", min(notas))