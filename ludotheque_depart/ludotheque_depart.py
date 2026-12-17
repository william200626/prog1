#auteur: William Levasseur Lafrenière 
#date: 2026-12-17
#description: Examen synthèse

"""La ludothèque du cégep — fichier de départ (examen synthèse sommatif).

Complète chaque fonction marquée « À compléter ». Ne modifie pas les fonctions
fournies (lire_entier et lire_texte). Renomme ce fichier ludotheque.py.

Auteur : <ton nom>
"""
import csv
import json
from pathlib import Path

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
DOSSIER = Path(__file__).parent
CHEMIN_CSV = DOSSIER / "jeux.csv"
CHEMIN_JSON = DOSSIER / "ludotheque.json"
NB_CHAMPS = 6
TARIF_PAR_JOUR = 0.50
DUREE_MAX_JOURS = 14
MAX_JOUEURS = 20


# ---------------------------------------------------------------------------
# Partie A — Programme principal et menu
# ---------------------------------------------------------------------------
def main():
    with open("ludotheque_depart/jeux.csv") as fichier:
        reader = csv.reader(fichier)
        next(reader)
        for ligne in reader:
            # dictionnaire_jeux[ligne[0]] = {
            #     "Code": ligne[0],
            #     "Titre": ligne[1],
            #     "categorie": ligne[2],
            #     "Joueurs": int(ligne[3]),
            #     "Dispo": int(ligne[4])
            # }
            dictionnaire_jeux.append(ligne)
    return dictionnaire_jeux


# ---------------------------------------------------------------------------
# Partie B — Fonctions sur un jeu (dictionnaire)
# ---------------------------------------------------------------------------
def creer_jeu(code, titre, categorie, joueurs_max, exemplaires, empruntes):
    """Renvoie un dictionnaire qui représente un jeu de société."""
    pass  # À compléter


def disponibles(jeu):
    """Renvoie le nombre d'exemplaires disponibles pour ce jeu."""
    pass  # À compléter


def emprunter(jeu):
    """Emprunte un exemplaire du jeu s'il en reste un.

    Args:
        jeu (dict): dictionnaire du jeu.

    Returns:
        bool: True si l'emprunt a été fait, False sinon.
    """
    pass  # À compléter


def formater_jeu(jeu):
    """Renvoie une chaîne résumant le jeu (ex. 'J01 - Catan (2/3 disponibles)')."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie C — Charger le fichier CSV
# ---------------------------------------------------------------------------
def jeu_depuis_ligne(ligne):
    """Crée un dictionnaire de jeu à partir d'une ligne CSV, ou renvoie None si elle est invalide."""
    pass  # À compléter


def charger_jeux(chemin):
    """Renvoie la liste des jeux du fichier CSV (liste vide si le fichier est absent)."""
    return []  # À compléter (renvoie une liste vide en attendant)


# ---------------------------------------------------------------------------
# Partie D — Chercher un jeu
# ---------------------------------------------------------------------------
def chercher_jeu(jeux, code):
    """Renvoie le jeu qui a ce code (majuscules ou minuscules), ou None."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie E — Afficher la collection
# ---------------------------------------------------------------------------
def afficher_jeux(jeux):
    """Affiche le tableau aligné des jeux et le total des exemplaires disponibles."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie F — Jeux pour un groupe
# ---------------------------------------------------------------------------
def jeux_pour_groupe(jeux, nb_joueurs, seulement_disponibles=True):
    """Renvoie la liste des jeux qui acceptent nb_joueurs (disponibles seulement, par défaut)."""
    pass  # À compléter


def afficher_jeux_pour_groupe(jeux):
    """Demande la taille du groupe et affiche les jeux disponibles qui conviennent."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie G — Emprunts par catégorie
# ---------------------------------------------------------------------------
def emprunts_par_categorie(jeux):
    """Renvoie un dictionnaire {catégorie: nombre d'exemplaires empruntés}."""
    pass  # À compléter


def afficher_emprunts_par_categorie(jeux):
    """Affiche les emprunts de chaque catégorie, du plus grand nombre au plus petit."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie H — Sauvegarder en JSON
# ---------------------------------------------------------------------------
def sauvegarder_json(chemin, jeux):
    """Écrit la liste de dictionnaires jeux dans le fichier JSON."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Saisies (FOURNIES — ne pas modifier)
# ---------------------------------------------------------------------------
def lire_entier(message, minimum, maximum):
    """Demande un entier entre minimum et maximum, jusqu'à ce qu'il soit valide."""
    while True:
        texte = input(message).strip()
        try:
            valeur = int(texte)
            if minimum <= valeur <= maximum:
                return valeur
            print(f"Erreur : entrez un nombre entre {minimum} et {maximum}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre entier.")


def lire_texte(message):
    """Demande un texte non vide et le renvoie sans espaces autour."""
    texte = input(message).strip()
    while texte == "":
        print("Erreur : ce champ est obligatoire.")
        texte = input(message).strip()
    return texte


# ---------------------------------------------------------------------------
# Partie I — Emprunter un jeu
# ---------------------------------------------------------------------------
def emprunter_jeu(jeux):
    """Demande un code et une durée, fait l'emprunt et affiche le coût de location."""
    pass  # À compléter


# dictionnaire_jeux = {"Code": [], "Titre": [], "Catégorie": [], "Joueurs": [], "Dispo": []}

dictionnaire_jeux = []

if __name__ == "__main__":
    main()


print("1. Jeux 2. Emprunter 3. Pour un groupe 4. Emprunt par catégorie 0. Quitter")
choix = lire_entier("Votre choix : ",minimum=0,maximum=4)


if choix == 1:
    for i in range (len(dictinnaire_jeux)):
        print(f"{dictionnaire_jeux[i][0]}{dictionnaire_jeux[i][1]}{dictionnaire_jeux[i][2]}{dictionnaire_jeux[i][3]}{dictionnaire_jeux[i][4]}{dictionnaire_jeux[i][5]}")

    # print(dictionnaire_jeux[1])
    # print(dictionnaire_jeux[2])
    # print(dictionnaire_jeux[3])
    # print(dictionnaire_jeux[4])
    # print(dictionnaire_jeux[5])
















