#!/bin/bash

set -eu

for script in "intensite.py" "recherche_plot.py"; do
    		if [ ! -f "$script" ]; then
        		echo "Erreur : Le script '$script' est introuvable." >&2
        		exit 1
    		fi
	done
DEBUT_DEF=${DEBUT:-400.0}
FIN_DEF=${FIN:-410.0}
read -r -p "Chemin du fichier spectre : " SPECTRE
read -p "Début de la plage de longueur d'onde (ex: 400) : " DEBUT
read -p "Fin de la plage de longueur d'onde (ex: 410) : " FIN

DEBUT=${DEBUT:-$DEBUT_DEF}
FIN=${FIN:-$FIN_DEF}

PAS=$(python3 -c "
import sys
DEBUT = float(sys.argv[1].replace(',', '.'))
FIN = float(sys.argv[2].replace(',', '.'))
if FIN <= DEBUT : 
	sys.exit(1)
print(round(FIN-DEBUT))
" "$DEBUT" "$FIN")

python3 intensite.py "$SPECTRE" "$PAS"
python3 recherche_plot.py resultats.txt "$DEBUT" "$FIN"
