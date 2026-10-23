"""
Classes Quiz, Questions, etc

"""

from utils import demander_choix, importer_json


class Question:
    """classe qui représente une question de quiz"""
    def __init__(self,id: int, theme:str, question: str, options: list, reponse: str):
        self.id = id
        self.theme = theme
        self.question = question
        self.options = options
        self.reponse = reponse

    def afficher_question(self):
        """Poser la question au joueur"""
        print(f"{self.question}")
        for i, option in enumerate(self.options):
              print(f"{i + 1}- {option}")
        
    def saisir_reponse(self):
        """Saisir la réponse du joueur"""
        choix = demander_choix("Quel est votre choix? ", nb_options= len(self.options))
        return choix
    
    def verifier_reponse(self, choix: int):
        """Vérifier si la réponse du joueur est correcte"""
        return self.reponse == self.options[choix - 1]


            
class Quiz:
    """classe Quiz qui contient les questions"""
    def __init__(self,questions_lst: list[Question]):
        self.questions_lst = questions_lst
        self.reponses_justes = []
        self.reponses_fausses = []

    def lancer_quiz(self):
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
                
    def compter_score(self):
        """Calculer le score du joueur"""
        
        
            

def transformer_questions(data):
    """Transformer les questions JSON en liste de classes QUESTION"""
    questions_lst = []
    for dict_q in data:
        q = Question(dict_q.get("id"),
                     dict_q.get("theme"),
                     dict_q.get("question"),
                     dict_q.get("options"),
                     dict_q.get("reponse"))
        questions_lst.append(q)
    return questions_lst
        

data = importer_json("data/questions.json","data/questions.json")
questions_lst = transformer_questions(data)
quiz = Quiz(questions_lst)
quiz.lancer_quiz()

            
            