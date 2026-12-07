#!/usr/bin/env python3
import matplotlib.pyplot as plt
import os
import sys
import re

index=os.path.expanduser(sys.argv[1])  if len(sys.argv) >=2 else "resultats.txt"
if not os.path.isfile(index):
    print(f"Fichier introuvable : {index}")
    sys.exit(1)

try:
    if len(sys.argv)>= 4:
        DEBUT = float(sys.argv[2].strip().replace(",","."))
        FIN=float(sys.argv[3].strip().replace(",","."))
    else:
        DEBUT = float(input("Longueur d'onde minimale (nm) : ").strip().replace(",","."))
        FIN= float(input("Longueur d'onde maximale (nm) : ").strip().replace(",","."))
except ValueError:
    print("Veuillez saisir des valeurs numériques valides.")
    sys.exit(1)

if DEBUT > FIN:
    print("La borne minimale doit être inférieure ou égale à la borne maximale.")
    sys.exit(1)

FenetreLongueurOnde=[]
I=[]
longueurOnde=[]
if os.path.isfile(index):
    with open (index, "r", encoding="utf-8") as fichier:

            # Ecriture du dictionnaire
        for ligne in fichier :
            if ligne.strip().startswith("Fenetre") :
                continue
            liste=re.findall(r"-?\d+\.?\d*", ligne)
            if len(liste)>=2:
                if float(liste[0])< FIN and float(liste[0]) > DEBUT : 
                    longueurOnde.append(float(liste[0]))
                    I.append(float(liste[1]))

print(I)
print(longueurOnde)

plt.plot(longueurOnde,I)
plt.xlabel("longueur d'onde (en nm)")
plt.ylabel("intensité")
plt.savefig("graphique.png", dpi=300, bbox_inches="tight")
plt.show()

