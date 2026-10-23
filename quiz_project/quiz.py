"""
Classes Quiz, Questions, etc

"""

from utils import demander_choix
from bonus.timer import limiter_temps, TEMPS_MAX
import random

NB_QUESTIONS_MIXTE = 10
NB_QUESTIONS_THEME = 5


class Question:
    """classe qui représente une question de quiz"""

    def __init__(self, id: int,
                 theme: str,
                 question: str,
                 options: list,
                 reponse: str):
        self.id = id
        self.theme = theme
        self.question = question
        self.options = options
        self.reponse = reponse

    def afficher_question(self) -> None:
        """Poser la question au joueur"""
        print(f"\n{self.question}")
        for i, option in enumerate(self.options):
            print(f"{i + 1}- {option}")

    def saisir_reponse(self) -> int:
        """Saisir la réponse du joueur"""
        choix = demander_choix("Quel est votre choix? ",
                               nb_options=len(self.options))
        return choix

    def verifier_reponse(self, choix: int) -> bool:
        """Vérifier si la réponse du joueur est correcte"""
        return self.reponse == self.options[choix - 1]


class Quiz:
    """classe Quiz qui contient les questions"""

    def __init__(self, questions_lst: list[Question], theme: str):
        self.questions_lst = questions_lst
        self.reponses_justes = []
        self.reponses_fausses = []
        self.theme = theme

    # def lancer_quiz(self) -> None:
    #     """Poser la totalité des questions du quiz"""
    #     for q in self.questions_lst:
    #         q.afficher_question()
    #         print(f"Vous avez {TEMPS_MAX} secondes")
    #         choix, duree, duree_lim = limiter_temps(
    #             q.saisir_reponse, TEMPS_MAX)
    #         if not duree_lim:
    #             print(f"Temps écoulé")
    #             self.reponses_fausses.append(q)
    #         if q.verifier_reponse(choix):
    #             print(f"Bonne réponse \n")
    #             self.reponses_justes.append(q)
    #         else:
    #             print(f"Mauvaise réponse \n")
    #             self.reponses_fausses.append(q)

    def lancer_quiz(self) -> None:
        """Poser la totalité des questions du quiz"""
        for q in self.questions_lst:
            q.afficher_question()
            choix = q.saisir_reponse()
            if q.verifier_reponse(choix):
                print(f"Bonne réponse \n")
                self.reponses_justes.append(q)
            else:
                print(f"Mauvaise réponse \n")
                self.reponses_fausses.append(q)

    def compter_score(self) -> float:
        """Calculer le score du joueur"""
        if len(self.questions_lst) == 0:
            return 0
        score = len(self.reponses_justes) / len(self.questions_lst) * 100
        return round(score, 2)

    def voir_resume(self) -> None:
        """Voir le résumé de la partie"""
        total_q = len(self.questions_lst)
        total_q_justes = len(self.reponses_justes)
        total_q_fausses = len(self.reponses_fausses)
        print(
            f"\n == == == == == Résumé de votre partie sous "
            f"le thème {self.theme} == == == == ==")
        print(f"Score: {self.compter_score()}% \n")
        print("\nBONNES REPONSES")
        print("--------------------")
        for q in self.reponses_justes:
            print(f"{q.question}\n")
        print("\nMAUVAISES REPONSES")
        print("--------------------")
        for q in self.reponses_fausses:
            print(f"{q.question} -> La bonne réponse est : {q.reponse}\n")
        print("\n===============================================")


def transformer_questions(data) -> list[Question]:
    """Transformer les questions JSON en liste de classes QUESTION"""
    questions_lst = []
    for dict_q in data:
        try:
            q = Question(dict_q["id"],
                         dict_q["theme"],
                         dict_q["question"],
                         dict_q["options"],
                         dict_q["reponse"])
            questions_lst.append(q)
        except (KeyError, TypeError):
            # TypeError: format dict non respectée
            # keyError: ex: Question manque clée réponse
            # -> je passe cette question
            print("Erreur: Une question avec une clée manquante")
    return questions_lst


def filtrer_questions(questions_lst, theme) -> list[Question]:
    """Filtrer les questions par theme"""
    if theme == "Mixte":
        questions_partie = questions_lst[:]
        nb = NB_QUESTIONS_MIXTE
    else:
        questions_partie = [q for q in questions_lst if q.theme == theme]
        nb = NB_QUESTIONS_THEME
    random.shuffle(questions_partie)
    questions_partie = questions_partie[:nb]
    return questions_partie

# data = importer_json("data/questions.json", [])
# questions_lst = transformer_questions(data)
# quiz = Quiz(questions_lst)
# quiz.lancer_quiz()
# print(quiz.compter_score())
