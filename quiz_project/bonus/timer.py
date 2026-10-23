"""
Gestion du temps

"""
import signal
import sys
import termios

# https://realpython.com/python-timer/
TEMPS_MAX = 10


def limiter_temps(saisie, TEMPS_MAX):
    """timer pour limiter le temps de réponse à chaque question
        renvoie choix, durée, durée rescpectée ou non"""
    debut = time.time()
    choix = saisie()
    duree_saisie = time.time() - debut
    bool_duree = duree_saisie <= TEMPS_MAX
    return choix, duree_saisie, bool_duree
