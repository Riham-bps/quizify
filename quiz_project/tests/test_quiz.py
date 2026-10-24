from quiz import Question, Quiz, transformer_questions, filtrer_questions


# Je réutilise cette question partout dans ce test
def creer_question(theme="Python"):
    return Question(1, theme, "2 + 2 ?", ["3", "4", "5"], "4")


# Question
# vérifier si la réponse est juste via option
def test_bonne_reponse():
    q = creer_question()
    assert q.verifier_reponse(2) is True


# vérifier si la réponse est fausse via option
def test_mauvaise_reponse():
    q = creer_question()
    assert q.verifier_reponse(1) is False


# Tester les scores
def test_score_quiz_vide():
    quiz = Quiz([], "Python")
    assert quiz.compter_score() == 0


def test_score_100():
    q = creer_question()
    quiz = Quiz([q], "Python")
    quiz.reponses_justes.append(q)
    assert quiz.compter_score() == 100


def test_score_50():
    q1 = creer_question()
    q2 = creer_question()
    quiz = Quiz([q1, q2], "Python")
    quiz.reponses_justes.append(q1)
    assert quiz.compter_score() == 50


# Transformer les questions
def test_transformer_ok():
    data = [{"id": 1, "theme": "Python", "question": "2 + 2 ?",
             "options": ["3", "4"], "reponse": "4"}]
    questions = transformer_questions(data)
    assert len(questions) == 1
    assert questions[0].reponse == "4"


def test_transformer_cle_manquante():
    data = [{"id": 1, "theme": "Python", "question": "?", "options": []}]
    assert transformer_questions(data) == []


# Filtrer les questions
def test_filtrer_par_theme():
    questions = [creer_question("Python"), creer_question("Histoire")]
    resultat = filtrer_questions(questions, "Python")
    assert len(resultat) == 1
    assert resultat[0].theme == "Python"


def test_filtrer_mixte():
    questions = [creer_question("Python"), creer_question("Histoire")]
    assert len(filtrer_questions(questions, "Mixte")) == 2


def test_filtrer_theme_inconnu():
    questions = [creer_question("Python")]
    assert filtrer_questions(questions, "Sport") == []


# Lancer les tests
if __name__ == "__main__":
    tests = [
        test_bonne_reponse,
        test_mauvaise_reponse,
        test_score_quiz_vide,
        test_score_100,
        test_score_50,
        test_transformer_ok,
        test_transformer_cle_manquante,
        test_filtrer_par_theme,
        test_filtrer_mixte,
        test_filtrer_theme_inconnu,
    ]
    for test in tests:
        test()
        print("OK  ", test.__name__)
    print("\nTous les tests sont passés")
