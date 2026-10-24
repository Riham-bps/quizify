import json
import csv
import os


# Etape1: Importer la data depuis un json
def importer_json(path, defaut_path=None):
    """Importer un fichier JSON"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            # load(f): return list/dict
            return json.load(f)
    except FileNotFoundError:
        print(f"Erreur: fichier {path} introuvable")
        return defaut_path
    except json.JSONDecodeError as e:
        print(f"Erreur de syntaxe JSON : {e}")
        return defaut_path
    except OSError as e:
        print(f"Erreur de lecture du fichier : {e}")
        return defaut_path


# Etape2: Sauvegarder la data dans un json
def sauver_en_json(path, data):
    """Sauvegarder les réponses dans un fichier JSON"""
    try:
        with open(path, "w", encoding="utf-8") as f:
            return json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError as e:
        print(f"Erreur d'écriture du fichier : {e}")


# Etape3: Vérifier si la réponse est validé parmi les choixs
def demander_choix(message, nb_options) -> int:
    """Choisir un nombre valide parmi les choix"""
    while True:
        reponse = input(message).strip()
        try:
            choix = int(reponse)
        except ValueError:
            print(f"Erreur: valeur invalide de la saisie. "
                  f"Veuillez entrer une valeur entre 1 et {nb_options} ")
            continue
        if 1 <= choix <= nb_options:
            # print(f"Choix {choix} enregistré")
            return choix
        print(f"Erreur: votre choix est invalide. "
              f"Veuillez entrer une valeur entre 1 et {nb_options}")


# Etape4: sauvegarder ce fichier à chaque score créé -> voir user
def sauver_csv(row, path="bonus/scoreboard.csv"):
    """Sauvegarder un joueur dans le fichier csv en le classant correctement"""
    try:
        rows = []
        file_exists = os.path.isfile(path)
        if file_exists:
            with open(path, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                # sauter la premiere ligne
                next(reader, None)
                rows = list(reader)
        rows.append(row)
        rows.sort(key=lambda r: float(r[2]), reverse=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Utilisateur", "Theme", "Score", "Date", "Time"])
            writer.writerows(rows)
    except (OSError, ValueError, IndexError) as e:
        print(f"Erreur: sauvegarde csv échouée : {e}")
