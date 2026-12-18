# Recherche d'intensité par plage de longueur d'onde

Ce projet a été fait dans le cadre d'un projet de M1 à l'Université de Montpellier sous la supervision d'Anna-Sophie Fiston-Lavier et Pierre Pompidor par Mahery Rakotojaona et Thomas Sirlan avec l'aide de Gemini.

Ce projet prend en entrée un fichier texte ('.txt'), ici par exemple 'spectre.txt'. Il doit être saisi après l'exécution du 'main.sh' et précédé de son chemin (par exemple '~/spectre.txt') s'il ne se trouve pas dans le même dossier que 'main.sh'. Le main demande ensuite deux valeurs, **Début** et **Fin**, qui doivent être des valeurs réelles positives (avec 'Fin' strictement supérieure à 'Début', ou laissées vides pour utiliser les valeurs par défaut '400.0' et '410.0'). À partir de ces deux bornes, 'main.sh' calcule automatiquement la plage (largeur 'Fin - Début', arrondie à l'entier le plus proche pour définir le pas transmis à 'intensite.py').

Le script lance ensuite 'intensite.py' pour extraire les données sur la plage demandée et afficher les intensités minimale et maximale dans le terminal (en générant le fichier 'resultats.txt'), puis ouvre l'interface graphique Matplotlib ('test.py'). Une fois la fenêtre ouverte, il est possible de zoomer et de recadrer la vue à l'aide des curseurs **Début (nm)** et **Fin (nm)** ainsi que des outils intégrés de Matplotlib, et de déplacer la fenêtre d'observation le long du spectre grâce aux boutons **Translation** (vers la gauche) et **Droite** (vers la droite). Une capture initiale du graphique est également enregistrée sous 'graphique.png'.

## Prérequis et lancement

* **Environnement** : Bash, Python 3 et 'matplotlib'.
* **Exécution** :
  '''bash
  chmod +x main.sh
  ./main.sh
  



