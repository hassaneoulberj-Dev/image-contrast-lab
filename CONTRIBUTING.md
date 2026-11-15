# Contribuer — Image Contrast Lab

Ce guide aide à proposer des corrections reproductibles pour ce projet académique.

## Signaler un problème

Décrire le comportement observé, le résultat attendu et les étapes pour reproduire le problème. Indiquer les versions des outils utilisés et joindre un exemple minimal lorsque cela est possible.

## Vérifications adaptées au projet

- Pour un problème d’import, préciser le format, la profondeur de pixels et les dimensions de l’image. Fournir un exemple synthétique reproductible.
- Pour une nouvelle méthode, documenter sa formule, ses paramètres et les types d’images acceptés dans le README.
- Exécuter `python -m unittest discover -s tests -v` après un changement des traitements ou métriques.
- Lancer `python -m streamlit run Application.py` et vérifier la démonstration, les réglages, les images invalides et les téléchargements.
- Conserver la distinction entre similarité avec l’original et amélioration de qualité : les métriques ne prouvent pas une utilité clinique.

## Proposer une modification

Créer une branche dédiée, limiter chaque commit à un changement cohérent et décrire sa motivation. Dans la demande de fusion, préciser les vérifications réalisées, leur résultat et les limites restantes. Actualiser la documentation lorsque le comportement ou les prérequis changent.
