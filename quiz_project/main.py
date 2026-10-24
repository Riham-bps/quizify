"""
Point d'entrée du programme

"""

from utils import importer_json, demander_choix
from quiz import Quiz, transformer_questions, filtrer_questions
from user import User, demander_nom


def afficher_menu() -> None:
    """Afficher le menu du quiz"""
    print("\n=========== QUIZIFY ===========")
    print("1. Jouer")
    print("2. Voir mes résultats")
    print("3. Quitter")


def choisir_theme(questions_lst) -> str:
    """Choisir le thème du quiz"""
    themes = sorted({q.theme for q in questions_lst})
    themes.append("Mixte")
    print("\nVeuillez choisir un thème parmi les suivants:")
    for i, theme in enumerate(themes, start=1):
        print(f"{i}- {theme}")
    choix = demander_choix("Votre choix: ", len(themes))
    return themes[choix - 1]


def lancer_partie(user: User) -> None:
    """Lancer une partie de jeu"""
    data = importer_json("data/questions.json", [])
    questions_lst = transformer_questions(data)
    if len(questions_lst) == 0:
        print("Aucune question n'est disponible. "
              "La liste des questions est vide!")
        return
    theme = choisir_theme(questions_lst)
    questions_partie = filtrer_questions(questions_lst, theme)
    quiz = Quiz(questions_partie, theme)
    quiz.lancer_quiz()
    quiz.voir_resume()
    user.ajouter_score(theme, quiz.compter_score())


def main() -> None:
    """Point d'entrée du programme
    Demande le nom du joueur
    Demande de faire un choix dans le menu"""
    nom = demander_nom()
    user = User(nom)
    print(f"Bienvenue {nom} dans QUIZIFY")
    while True:
        afficher_menu()
        choix = demander_choix("Votre choix: ", 3)
        if choix == 1:
            lancer_partie(user)
        elif choix == 2:
            user.voir_resultats()
        elif choix == 3:
            print(f"Au revoir {nom}")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n Au revoir!")
