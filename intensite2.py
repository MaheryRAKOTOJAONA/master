#!/usr/bin/env python3

import os, re, sys
if len(sys.argv)<2:
	sys.exit(1)
spectre=os.path.expanduser(sys.argv[1])
i=0
somme = 0
lecture= False
dico_fenetres={}
Lintensite=[]
pas = int(sys.argv[2]) if len(sys.argv)>=3 else 10
if os.path.isfile(spectre) :
	with open(spectre,mode="r",encoding="utf-8") as fichier :
		for ligne in fichier : 
			if "Begin Spectral Data" in ligne :
				lecture = True 
				continue
			if "End Spectral Data" in ligne :
				lecture = False 
				break
			if lecture==True : 
				liste=re.findall(r"-?\d+\.?\d*",ligne)
				lo=float(liste[0])
				intensite=float(liste[1])
				somme+=float(liste[1])
				Lintensite.append(float(liste[1]))
				debut=int(lo//pas)*pas
				cle=(debut,debut+pas)
				i+=1

				if cle not in dico_fenetres:
					dico_fenetres[cle]=[]
				dico_fenetres[cle].append(intensite)
else :
	print("Le fichier est introuvable")
	sys.exit(1)
print(i)
print(max(Lintensite))
print(min(Lintensite))
print(somme/i)
