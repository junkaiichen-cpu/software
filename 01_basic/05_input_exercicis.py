###
# Exercicis - input()
# Practica l'entrada de dades i la conversió de tipus amb exemples de telecomunicacions.
###

# Exercici 1
# Demana el nom d'un tècnic i el nom de la xarxa que està instal·lant.
# Després, mostra un missatge amb aquesta informació.

Nom=str(input("nom de tècnic"))

Nom2=str(input("nom de xarxa"))

print(f"nom de tècnic:{Nom}; nom de xarxa: {Nom2}")
# Exercici 2
# Demana la longitud d'un enllaç de fibra en quilòmetres i la velocitat de transmissió
# en Gbps. Mostra quants segons caldrien per transmetre 1 GB de dades.
# Suposa que 1 GB = 8 Gb i que la velocitat es manté constant.

Fibra=float(input("fibra en quilòmetres"))
Velocidad=float(input("Velocidad de transmissió"))
temps_segons= 8/Velocidad
print(f"L'enllaç de {Fibra} km necessita {temps_segons} segons per transmetre 1 GB.")

# Exercici 3
# Demana el nombre d'hores de feina i el preu per hora d'una instal·lació de xarxa.
# Demana també el preu del material.
# Mostra el cost total de la instal·lació.

hores= int(input("hores de feina"))
preu= float(input("preu de inta"))
preu_ma=float(input("preude material"))
total=preu+preu_ma
print(f"el preu total és:{total}")