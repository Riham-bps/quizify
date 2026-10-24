"""
Gestion des utilisateurs et scores

"""

from datetime import datetime
from utils import sauver_en_json, importer_json, sauver_csv


class User:
    """Classe qui définit le joueur"""

    def __init__(self, nom: str):
        self.nom = nom
        # path pour ajouter utilisateur nouveau
        self.path = "data/utilisateurs.json"
        # data des utilisateurs : dict de dicts
        # {"Alice": {"scores": [dict,dict]} ,
        # "Bob": {"scores": [dict,dict]}}....}
        self.data = importer_json("data/utilisateurs.json", {})
        # Vérifier si la data est un dict??
        if not isinstance(self.data, dict):
            print("Erreur: Fichier des utilisateur mal formé.")
            self.data = {}
        # Création nouveau jour
        if not self.existe_user():
            self.data[self.nom] = {"scores": []}

    def existe_user(self) -> bool:
        """Vérifier si joueur est déjà enregistré dans ma db"""
        return self.nom in self.data

    def ajouter_score(self, theme: str, score: float) -> None:
        """Ajouter le score d'une partie à un jour"""
        maintenant = datetime.now() # date et heure locales
        date = maintenant.strftime("%Y-%m-%d")
        time = maintenant.strftime("%H:%M") 
        lst_scores = self.data[self.nom]["scores"]
        lst_scores.append({"theme": theme, "score": score,
                          # Formatage personnalisé: 2026-10-23
                           "date": date,
                           "time": time})
        sauver_csv([self.nom, theme, score, date, time], path="bonus/scoreboard.csv")
        sauver_en_json(self.path, self.data)

    def voir_resultats(self) -> None:
        """Afficher les résultats du joueur"""
        scores = self.data[self.nom]["scores"]
        if not scores:
            print("Vous n'avez pas encore joué pour accéder aux résultats")
            return
        for partie in scores:
            print(
                f"{partie['date']} | {partie['time']} | "
                f"{partie['theme']} | {partie['score']}%")


# Interface QUIZIFY
def demander_nom() -> str:
    """Demander nom du joueur"""
    nom = input("Quel est votre nom: ").strip()
    while not nom:
        print("Erreur: le nom ne peut pas être vide")
        nom = input("Quel est votre nom: ").strip()
    return nom
