#!/bin/bash

set -eu


re='^[0-9]+([.][0-9]+)?$'
txt='^.+\.txt$'



while true; do 

    read -r -p "Chemin du fichier spectre : " SPECTRE
    SPECTRE="${SPECTRE/#\~/$HOME}"
    if [[ "$SPECTRE" =~ $txt ]]; then
        break
    fi
    echo "Erreur : pas le bon format" >&2
done

if [ ! -f "$SPECTRE" ]; then
    echo "Erreur : le fichier est introuvable" >&2
    exit 1
fi

DEBUT_DEF=${DEBUT:-400.0}
FIN_DEF=${FIN:-410.0}

while true; do
    read -p "Début de la plage de longueur d'onde (ex: 400) : " DEBUT
    if [[ -z "$DEBUT" || "$DEBUT" =~ $re ]]; then
        break
    fi
    echo "Erreur : entrez un nombre positif valide." >&2
done
while true; do
    read -p "Fin de la plage de longueur d'onde (ex: 410) : " FIN
    if [[ -z "$FIN" || "$FIN" =~ $re ]]; then
        break
    fi
    echo "Erreur : entrez un nombre positif valide." >&2
done


for script in "intensite.py" "recherche_plot.py"; do
                if [ ! -f "$script" ]; then
                        echo "Erreur : Le script '$script' est introuvable." >&2
                        exit 1
                fi
        done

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


#python3 intensite.py "$SPECTRE" "$PAS"
DERNIERE_LIGNE=$(python3 intensite.py "$SPECTRE" "$PAS" | tee /dev/tty | tail -n 1)
read -r maxI minI <<< "$DERNIERE_LIGNE"
#read -r maxI minI < <(python3 intensite.py "$SPECTRE" "$PAS")

echo "Intensité minimum : $minI"
echo "Intensité maximum : $maxI"

QT_LOGGING_RULES="*.debug=false;qt.qpa.*=false" \
  python3 -W ignore::UserWarning recherche_plot.py resultats.txt "$minI" "$maxI"
