#!/usr/bin/env python3
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
import os
import sys
import re

index = os.path.expanduser(sys.argv[1]) if len(sys.argv) >= 2 else "resultats.txt"
if not os.path.isfile(index):
    print(f"Fichier introuvable : {index}")
    sys.exit(1)

try:
    if len(sys.argv) >= 4:
        DEBUT = float(sys.argv[2].strip().replace(",", "."))
        FIN = float(sys.argv[3].strip().replace(",", "."))
    else:
        DEBUT = float(input("Longueur d'onde minimale (nm) : ").strip().replace(",", "."))
        FIN = float(input("Longueur d'onde maximale (nm) : ").strip().replace(",", "."))
except ValueError:
    print("Veuillez saisir des valeurs numériques valides.")
    sys.exit(1)

if DEBUT > FIN:
    print("La borne minimale doit être inférieure ou égale à la borne maximale.")
    sys.exit(1)

toutes_longueurs = []
toutes_intensites = []



with open(index, "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        if ligne.strip().startswith("Fenetre"):
            continue
        liste = re.findall(r"-?\d+\.?\d*", ligne)
        if len(liste) >= 2:
            toutes_longueurs.append(float(liste[0]))
            toutes_intensites.append(float(liste[1]))

min_global = min(toutes_longueurs) if toutes_longueurs else DEBUT
max_global = max(toutes_longueurs) if toutes_longueurs else FIN

# Bornage automatique des valeurs initiales dans [min_global, max_global]
DEBUT = max(min_global, min(max_global, DEBUT))
FIN = max(min_global, min(max_global, FIN))
if DEBUT > FIN:
    DEBUT = FIN

def filtrer_donnees(borne_min, borne_max):
    x_filtres = []
    y_filtres = []
    for wl, val in zip(toutes_longueurs, toutes_intensites):
        if borne_min <= wl <= borne_max:
            x_filtres.append(wl)
            y_filtres.append(val)
    return x_filtres, y_filtres

debut_actuel = DEBUT
fin_actuel = FIN

x_init, y_init = filtrer_donnees(debut_actuel, fin_actuel)

fig, ax = plt.subplots()
# On laisse de la place en bas pour deux curseurs et le bouton
plt.subplots_adjust(bottom=0.28)

(ligne,) = ax.plot(x_init, y_init)
ax.set_xlabel("longueur d'onde (en nm)")
ax.set_ylabel("intensité")

fig.savefig("graphique.png", dpi=300, bbox_inches="tight")

# Curseurs Début et Fin
ax_debut = plt.axes([0.22, 0.14, 0.65, 0.03])
ax_fin = plt.axes([0.22, 0.08, 0.65, 0.03])

slider_debut = Slider(
    ax=ax_debut,
    label="Début (nm)",
    valmin=min_global,
    valmax=max_global,
    valinit=debut_actuel,)

slider_fin = Slider(
    ax=ax_fin,
    label="Fin (nm)",
    valmin=min_global,
    valmax=max_global,
    valinit=fin_actuel,)

# Bouton pour décaler vers la gauche
ax_gauche = plt.axes([0.22, 0.015, 0.16, 0.04])
btn_gauche = Button(ax_gauche, "<- Translation")

# Bouton pour décaler vers la droite
ax_droite = plt.axes([0.40, 0.015, 0.16, 0.04])
btn_droite = Button(ax_droite, "Translation ->")


# Empêche les mises à jour en boucle quand on synchronise les curseurs
en_mise_a_jour = False


def actualiser_affichage():
    x_maj, y_maj = filtrer_donnees(debut_actuel, fin_actuel)
    ligne.set_data(x_maj, y_maj)
    if x_maj:
        ax.set_xlim(min(x_maj), max(x_maj))
        ax.set_ylim(min(y_maj), max(y_maj))
    fig.canvas.draw_idle()


def synchroniser_curseurs():
    global en_mise_a_jour
    en_mise_a_jour = True
    slider_debut.set_val(debut_actuel)
    slider_fin.set_val(fin_actuel)
    en_mise_a_jour = False


def changer_debut(val):
    global debut_actuel, fin_actuel
    if en_mise_a_jour:
        return
    debut_actuel = val
    if debut_actuel > fin_actuel:
        fin_actuel = min(max_global, debut_actuel + 1)
        synchroniser_curseurs()
    actualiser_affichage()


def changer_fin(val):
    global debut_actuel, fin_actuel
    if en_mise_a_jour:
        return
    fin_actuel = val
    if fin_actuel < debut_actuel:
        debut_actuel = max(min_global, fin_actuel - 1)
        synchroniser_curseurs()
    actualiser_affichage()


def decaler_gauche(event):
    global debut_actuel, fin_actuel
    largeur = fin_actuel - debut_actuel
    # Pas de décalage : la largeur de fenêtre (ou 10 nm si largeur = 0)
    pas = largeur if largeur > 0 else 10.0

    nouveau_debut = debut_actuel - pas
    nouvelle_fin = fin_actuel - pas

    if nouveau_debut < min_global:
        nouveau_debut = min_global
        nouvelle_fin = min(max_global, nouveau_debut + largeur)

    nouvelle_fin = max(min_global, min(max_global, nouvelle_fin))
    nouveau_debut = max(min_global, min(nouvelle_fin, nouveau_debut))
    
    debut_actuel = nouveau_debut
    fin_actuel = nouvelle_fin
    synchroniser_curseurs()
    actualiser_affichage()

def decaler_droite(event):
    global debut_actuel, fin_actuel
    largeur = fin_actuel - debut_actuel
    pas = largeur if largeur > 0 else 10.0

    nouveau_debut = debut_actuel + pas
    nouvelle_fin = fin_actuel + pas

    if nouvelle_fin > max_global:
        nouvelle_fin = max_global
        nouveau_debut = max(min_global, nouvelle_fin - largeur)

    nouvelle_fin = max(min_global, min(max_global, nouvelle_fin))
    nouveau_debut = max(min_global, min(nouvelle_fin, nouveau_debut))

    debut_actuel = nouveau_debut
    fin_actuel = nouvelle_fin
    synchroniser_curseurs()
    actualiser_affichage()


btn_droite.on_clicked(decaler_droite)

slider_debut.on_changed(changer_debut)
slider_fin.on_changed(changer_fin)
btn_gauche.on_clicked(decaler_gauche)

plt.show()