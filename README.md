# TP 3 — Héritage en Python

## Exercices

1. **Gestion des employés** (`employe.py`) — `Employe`, `Manager` et `Developpeur` utilisent `super()` et redéfinissent le calcul du salaire. La représentation héritée appelle `salaire_total()` sur chaque objet.
2. **Bibliothèque** (`document.py`, `bibliotheque.py`) — `Livre` et `Magazine` héritent de `Document` et personnalisent l’affichage. Une bibliothèque stocke les documents et permet de les rechercher.

Les extensions comprennent `est_recent()` et la conversion JSON avec restauration des types de documents. Par défaut, un document est récent s’il date de l’année courante ou des quatre années précédentes.

## Exécution dans VS Code

Ouvrir le dossier du projet avec Python 3.8 ou supérieur, puis lancer dans le terminal.

```powershell
python demo.py
python -m unittest -v
```

Sous Windows, `py -3` peut remplacer `python`.
