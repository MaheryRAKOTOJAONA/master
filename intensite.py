#!/usr/bin/env python3
import os, sys, re

if len(sys.argv)<2:
    print("Il n'y a pas d'argument")
    sys.exit(1)

# Récupère le pas en 2e argument si présent, sinon 10 par défaut

pas = int(sys.argv[2]) if len(sys.argv) >= 3 else 10
if pas <= 0:
    print("Le pas doit être un entier strictement positif")
    sys.exit(1)
# Chemin du fichier texte en entrée

spectre= os.path.expanduser(sys.argv[1])

#Variables

i=0
FenetreLongueurOnde={}
sommeI=0.0
I=[]

if os.path.isfile(spectre):
    with open (spectre, "r", encoding="utf-8") as fichier:

        # Plage de selection des données

        for ligne in fichier:
            if "#" in ligne:
                continue
            
            # Ecriture du dictionnaire

            liste=re.findall(r"-?\d+\.?\d*", ligne)
            if len(liste)>=2:
                longueurOnde=float(liste[0])
                intensite=float(liste[1])
                sommeI+=intensite
                I.append(float(liste[1]))

                #Definition du pas
                
                debut=int(longueurOnde//pas)*pas
                cle=(debut, debut+pas)

                if cle not in FenetreLongueurOnde:
                    FenetreLongueurOnde[cle]=[]
                FenetreLongueurOnde[cle].append((longueurOnde, intensite))
                i+=1
        
else:
    print("fichier introuvable")
    sys.exit(1)

# Petit détail sur les valeurs d'intensité générales

print("\n")
print("--------------Données globales--------------")
print("\n")
maxI=max(I)
minI=min(I)
if i>0:
    print(f"La valeur d'intensité moyenne est : {sommeI/i:.2f}")
    print("Le nombre de données d'intensité est: ", i)
    print("La valeur d'intensité maximum est : ", maxI)
    print("La valeur d'intensité minimum est : ", minI)

# Données triés par fenetre de longueur d'onde

for cle in FenetreLongueurOnde:

    FenetreLongueurOnde[cle].sort(key=lambda couple: couple[0])

print("\n")
print("--------------Données par plage de longueur d'onde--------------")
print("\n")
with open("resultats.txt", "w" , encoding="utf-8")as fichier:
    fichier.write(f"--------------Le Pas est de {pas}--------------\n")
    for cle in sorted(FenetreLongueurOnde):
        valeurs = FenetreLongueurOnde[cle]
        intensites_triees = sorted(intensite for _, intensite in valeurs)

        nb = len(intensites_triees)
        minimum = intensites_triees[0]
        maximum = intensites_triees[-1]
        moyenne = sum(intensites_triees) / nb

        print(f"    Fenetre {cle[0]}-{cle[1]} nm : nb={nb}, min={minimum}, moy={moyenne:.2f}, max={maximum}")

        #-----------Ecriture des resultats-----------

        print(f"\n  Fenetre {cle[0]}-{cle[1]} nm : nb={nb}, min={minimum}, moy={moyenne:.2f}, max={maximum}\n ", file = fichier)
        for LO, inten in valeurs:
            fichier.write(f"{LO}  {inten}\n")

print(f"{maxI} {minI}")
