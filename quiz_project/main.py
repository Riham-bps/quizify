"""
Point d'entrée du programme

"""

from utils import importer_json, demander_choix
from quiz import Quiz, transformer_questions


def demander_nom():
    """Demander nom du joueur"""
    nom = input("Quel est votre nom: ").strip()
    while not nom:
        print("Erreur: le nom ne peut pas être vide")
        nom = input("Quel est votre nom: ").strip()
    return nom


def afficher_menu():
    """Afficher le menu du quiz"""
    print("\n=========== QUIZIFY ===========")
    print("1. Jouer")
    print("2. Voir mes résultats")
    print("3. Quitter")


def lancer_partie():
    """Importer les questions depuis JSON et lancer une partie de jeu"""
    data = importer_json("data/questions.json", [])
    questions_lst = transformer_questions(data)
    if len(questions_lst) == 0:
        print("Aucune question n'est disponible."
              "La liste des questions est vide!")
    quiz = Quiz(questions_lst)
    quiz.lancer_quiz()
    print(f"Votre score est: {quiz.compter_score()}")
    quiz.voir_resultats()


def main():
    """Point d'entrée du programme
    Demande le nom du joueur
    Demande de faire un choix dans le menu"""
    nom = demander_nom()
    print(f"Bienvenue {nom} dans QUIZIFY")
    while True:
        afficher_menu()
        choix = demander_choix("Votre choix: ", 3)
        if choix == 1:
            print("ff")
            lancer_partie()
        elif choix == 2:
            print("Bientot dispo")
            break
        elif choix == 3:
            print(f"Au revoir {nom}")
            break


if __name__ == "__main__":
    main()
