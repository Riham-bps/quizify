import json
import csv
import os
import tempfile

import utils
from utils import importer_json, sauver_en_json, sauver_csv, demander_choix

# python créé un dossier temporaire jetable pour tests
DOSSIER_TEMP = tempfile.mkdtemp()


# mettre le fichier dans dossier temporaire
def chemin(nom):
    return os.path.join(DOSSIER_TEMP, nom)


# json
# tester si sauvegarder en json recoit la data
def tester_sauver_json():
    path = chemin("test.json")
    data = {"Alice": {"scores": []}}
    sauver_en_json(path, data)
    assert importer_json(path) == data


# tester encodage utf8 ensure_ascii=False(accents)
def test_json_accents():
    path = chemin("accents.json")
    sauver_en_json(path, {"theme": "Géographie"})
    assert importer_json(path) == {"theme": "Géographie"}


# tester chemin introuvable
def test_json_fichier_introuvable():
    assert importer_json(chemin("existe_pas.json"), {}) == {}


def test_json_mal_forme():
    path = chemin("casse.json")
    with open(path, "w") as f:
        f.write("{ pas du json")
    assert importer_json(path, {}) == {}


# demander choix
def fausse_saisie(reponses):
    """Remplace input() par une liste de réponses toutes prêtes"""
    # iter(reponses) me permet de transformer ma liste en file d'attente
    reponses = iter(reponses)
    utils.input = lambda message: next(reponses)


def test_choix_valide():
    fausse_saisie(["2"])
    assert demander_choix("Choix ? ", 3) == 2


# test strip (espace autour du choix)
def test_choix_avec_espaces():
    fausse_saisie(["  3  "])
    assert demander_choix("Choix ? ", 3) == 3


def test_choix_redemande_si_lettres():
    fausse_saisie(["abc", "1"])
    assert demander_choix("Choix ? ", 3) == 1


# tester options de valeur ou type incorrects
def test_choix_redemande_si_hors_limite():
    fausse_saisie(["0", "4", "-1", "2"])
    assert demander_choix("Choix ? ", 3) == 2


# csv
def lire_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def test_csv_cree_avec_entete():
    path = chemin("score1.csv")
    sauver_csv(["Alice", "Python", 80, "2026-10-24", "14:30"], path)
    lignes = lire_csv(path)
    assert lignes[0] == ["Utilisateur", "Theme", "Score", "Date", "Time"]
    assert lignes[1][0] == "Alice"


def test_csv_trie_du_meilleur_au_pire():
    path = chemin("score2.csv")
    sauver_csv(["Alice", "Python", 50, "2026-10-24", "14:30"], path)
    sauver_csv(["Bob", "Python", 90, "2026-10-24", "14:31"], path)
    sauver_csv(["Chloe", "Python", 70, "2026-10-24", "14:32"], path)
    noms = [ligne[0] for ligne in lire_csv(path)[1:]]
    assert noms == ["Bob", "Chloe", "Alice"]


# Lancer les tests
if __name__ == "__main__":
    tests = [
        tester_sauver_json,
        test_json_accents,
        test_json_fichier_introuvable,
        test_json_mal_forme,
        test_choix_valide,
        test_choix_avec_espaces,
        test_choix_redemande_si_lettres,
        test_choix_redemande_si_hors_limite,
        test_csv_cree_avec_entete,
        test_csv_trie_du_meilleur_au_pire,
    ]
    for test in tests:
        test()
        print("OK  ", test.__name__)
    print("\nTous les tests sont passés")
