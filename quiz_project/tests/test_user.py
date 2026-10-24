import user
from user import User

# Pour ne pas impacter ou écrire dans les fichiers csv et json
# je remplace les deux fonct par des fonct qui ne font rien(None)
user.sauver_csv = lambda *args, **kwargs: None
user.sauver_en_json = lambda *args, **kwargs: None

NOM_USER = "user_test"


def test_nouveau_user_cree():
    u = User(NOM_USER)
    assert u.existe_user() is True
    assert u.data[NOM_USER] == {"scores": []}


def test_joueur_inconnu():
    u = User(NOM_USER)
    u.nom = "usertest0"
    assert u.existe_user() is False


def test_ajouter_score():
    u = User(NOM_USER)
    u.ajouter_score("Géographie", 80)
    scores = u.data[NOM_USER]["scores"]
    assert len(scores) == 1
    assert scores[0]["theme"] == "Géographie"
    assert scores[0]["score"] == 80


def test_ajouter_score_heure_date():
    u = User(NOM_USER)
    u.ajouter_score("Géographie", 80)
    partie = u.data[NOM_USER]["scores"][0]
    assert len(partie["date"]) == 10
    assert len(partie["time"]) == 5


# Lancer les tests
if __name__ == "__main__":
    tests = [
        test_nouveau_user_cree,
        test_joueur_inconnu,
        test_ajouter_score,
        test_ajouter_score_heure_date
    ]
    for test in tests:
        test()
        print("OK  ", test.__name__)
    print("\nTous les tests sont passés")
