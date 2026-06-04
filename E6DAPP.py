#DAPP
#listas ordenadas
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("DANIEL ALFONSO IV")
print(Fore.RED + titulo + Style.RESET_ALL)

#Se decalra una lista ordenada con los días del mes
dias = [31,28,31,30,31,30,31,31,30,31,30,31]
#Se declara otra lista con los meses
nombre_mes = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
              "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
#se usa un while para recorrer
while True:
    mes = int(input("Introduce un mes (1-12):"))
    #Se compara usando un if
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes>=1 and mes<=12: break
print("El mes de",nombre_mes[mes-1],"tiene",dias[mes-1],"días.")