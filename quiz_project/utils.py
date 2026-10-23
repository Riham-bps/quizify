"""
Fonctions utilitaires

"""
import json


# Etape1: Importer la data depuis un json
def importer_json(path, defaut_path):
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


# Etape2: Sauvegarder la data dans un json
def sauver_en_json(path, data):
    """Sauvegarder les réponses dans un fichier JSON"""
    try:
        with open(path, "w", encoding="utf-8") as f:
            return json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError as e:
        print(f"Erreur d'écriture du fichier : {e}")


# Etape3: Vérifier si la réponse est validé parmi les options
def demander_option(message, nb_options):
    """Choisir un nombre valide parmi les options"""
    while True:
        reponse = input(message).strip()
        try:
            option_user = int(reponse)
        except ValueError:
            print(f"Erreur: valeur invalide de la saisie.\n"
                  "Veuillez entrer une valeur entre 1 et {nb_options} ")
            continue
        if 1 <= option_user <= nb_options:
            print(f"Choix {option_user} enregistré.")
            return option_user
        print(f"Erreur: votre choix est invalide.\n"
              "Veuillez entrer une valeur entre 1 et {nb_options}")
