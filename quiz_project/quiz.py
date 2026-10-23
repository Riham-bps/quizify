"""
Classes Quiz, Questions, etc

"""

from utils import demander_choix


class Question:
    """classe qui représente une question de quiz"""
    def __init__(self,id: int, theme:str, question: str, options: list, reponse):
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


            
            
            

q = Question(1, "python", "Quelle méthode?", ["aaa", "bbb", "ccc"], "ccc")
q.afficher_question()
choix = q.saisir_reponse()
print(q.verifier_reponse(choix))