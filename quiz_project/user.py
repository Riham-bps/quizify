"""
Gestion des utilisateurs et scores

"""

from datetime import datetime
from utils import sauver_en_json, importer_json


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

    def existe_user(self):
        """Vérifier si joueur est déjà enregistré dans ma db"""
        return self.nom in self.data

    def ajout_score(self, theme: str, score: float):
        """Ajouter le score d'une partie à un jour"""
        maintenant = datetime.now()  # date et heure locales
        lst_scores = self.data[self.nom]["scores"]
        lst_scores.append({"theme": theme, "score": score,
                          # Formatage personnalisé: 2026-10-23
                           "date": maintenant.strftime("%Y-%m-%d"),
                           "time": maintenant.strftime("%H:%M")})
        sauver_en_json(self.path, self.data)

    def voir_resultats(self):
        """Afficher les résultats du joueur"""
        scores = self.data[self.nom]["scores"]
        if not scores:
            print("Vous n'avez pas encore joué pour accéder aux résultats")
            return
        for partie in scores:
            print(
                f"{partie['date']} | {partie['time']} | "
                f"{partie['theme']} | {partie['score']}%")


# u = User("Riham")
# print(u.data)
