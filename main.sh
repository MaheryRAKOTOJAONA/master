#!/bin/bash

set -e

if
	for script in "intensite.py" "recherche_plot.py"; do
    		if [ ! -f "$script" ]; then
        		echo "Erreur : Le script '$script' est introuvable." >&2
        		exit 1
    		fi
	done
else 
	python3 intensite.py
fi
