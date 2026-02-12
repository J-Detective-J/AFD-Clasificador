import os

#intente split, no sirvio :(

def digito(num):
    return str(num)[0]



Archivo = 'Entrada.txt'

try:
    with open(Archivo) as file:
        Lista = file.readlines()

    
        for i, linea in enumerate(Lista):
           
            if digito(linea.strip()) == "1":
                print("ACEPTA")
            else:
                print("NO ACEPTA")

except FileNotFoundError:
    print("Error: El archivo '{Archivo}' no fue encontrado.")