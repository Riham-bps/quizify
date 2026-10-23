# FDI-ELM2 / Projet Final : Quizify

## Description du projet

Le projet a pour objectif de développer une application interactive de génération de quiz, développée en Python.
L’utilisateur pourra répondre à des quiz thématiques, suivre sa progression, et ses résultats seront sauvegardés automatiquement.

## Prérequis

- Python 3.10 ou plus
- Module `requests` (uniquement pour le bonus API)

## Lancer le projet

```
cd quiz_project
python3 main.py
```

## Fonctionnalités

### Base obligatoire

- **Chargement d'un quiz** : les questions sont chargées depuis `data/questions.json` et affichées une par une
- **Calcul du score** : à la fin du quiz, affichage du score obtenu et du résumé des réponses correctes / incorrectes
- **Sauvegarde des résultats** : le score et la progression sont enregistrés automatiquement dans `data/utilisateurs.json`
- **Menu interactif** : jouer, voir ses résultats, quitter
- **Gestion des erreurs** : saisies incorrectes, fichiers absents ou JSON invalide

### Bonus

- **Timer** : temps limité pour répondre à chaque question
- **API externe** : chargement de questions depuis Open Trivia Database
- **Quiz personnalisés** : choix du thème selon les préférences de l'utilisateur
- **Scoreboard global** : classement de tous les joueurs dans `bonus/scoreboard.csv`

## Architecture du projet

```
quiz_project/
├── main.py              # Point d'entrée du programme (menu)
├── quiz.py              # Classes Quiz, Question
├── user.py              # Gestion des utilisateurs et des scores
├── utils.py             # Fonctions utilitaires (lecture/écriture JSON, saisies)
├── data/
│   ├── questions.json   # Banque de questions
│   └── utilisateurs.json # Progression des utilisateurs
└── bonus/
    ├── timer.py         # Gestion du temps
    ├── api.py           # Requête API externe
    └── scoreboard.csv   # Tableau des scores global
```

## Gestion des erreurs

- Choix invalide dans le menu ou dans les réponses → message d'erreur et nouvelle saisie
- `questions.json` absent ou mal formé → message clair, le programme ne plante pas
- `utilisateurs.json` absent → créé automatiquement
- API indisponible (bonus) → retour aux questions locales
- `Ctrl+C` → sortie propre du programme

## Workflow Git

### Branches

- `main` : rendu final, version stable, celle qui sera lancée le jour de la soutenance
- Pas de branche `dev` : projet individuel et de petite taille, je travaille directement sur `main`

### Commits

- `feat: description de la fonctionnalité` : ajouter une fonctionnalité
- `fix: description du bug` : corriger un bug
- `docs: mise à jour du README` : modifier le README

## Auteur

- bassim_r
