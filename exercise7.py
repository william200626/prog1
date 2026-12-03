# NB_ETUDIANT = 3
# def groupe(groupe):
#     print("" * 30)
#     print(groupe)
#     print("" * 30)
#     total = 0
#     for i in range(1, NB_ETUDIANT + 1):
#         valide = False
#         while not valide:
#             try:
#                 note = float(input(F"Note {i} : "))
#                 if 0 <= note <= 100:
#                     valide = True
#                 else:
#                     print("La note doit être entre 0 et 100")
#             except ValueError:
#                 print
#                 ("Ce n'est pas un nombre")
#         total += note
#     print(f"Moyenne : {total / NB_ETUDIANT:.1f}")


# groupe(groupe=("Groupe 01"))
# groupe(groupe=("Groupe 02"))
# groupe(groupe=("Groupe 03"))
#------------------------------------

# def afficher_titre():
#     print("--- Bibliothèque du cégep ---")

# def afficher_heures_semaine():
#     print("Lundi au jeudi : 8 h à 21 h")
#     print("Vendredi : 8 h à 17 h")

# def afficher_heures_fin_semaine():
#     print("Samedi et dimanche : fermé")

# afficher_titre()
# afficher_heures_semaine()
# afficher_heures_fin_semaine()
# print("Bonne session!")
# afficher_titre()

#------------------------------------
# def afficher_menu():
#     print("1. Emprunter un livre")
#     print("2. Retourner un livre")
#     print("3. Quitter")

# def Afficher_Au_Revoir():
#     print("Merci et à bientôt!")

# afficher_menu()
# Afficher_Au_Revoir()
#------------------------------------

# LARGEUR = 40

# def afficher_ligne():
#     print(f"{"-" * LARGEUR}")

# def afficher_regles():
#     afficher_ligne()
#     print(F"{"RÈGLE DE LA BIBLIOTHÈQUE":^{LARGEUR}}")
#     afficher_ligne()
#     print("1. Parler à voix basse.\n2. Aucune nourriture près des ordinateurs.\n3. Rapporter les livres au comptoir.\n4. Réserver les salles de travail en ligne.")
#     afficher_ligne()

# afficher_regles()

#------------------------------------
# NOM_GYM = "Gym Les Diablos"
# LARGEUR = 32
# JOURS = ("Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche")
# HEURES = ("6 h - 22 h", "6 h - 22 h", "6 h - 22 h", "6 h - 22 h", "6 h - 20 h", "8 h - 18 h", "Fermé")

# def afficher_baniere():
#     print("=" * LARGEUR)
#     print(f"{"Gym les Diablos":^{LARGEUR}}")
#     print("=" * LARGEUR)
#     afficher_horaire()

# def afficher_horaire():
#     for i in range(len(JOURS)):
#         print(f"{JOURS[i]:<12} {HEURES[i]:>19}")

# afficher_baniere()
#------------------------------------

def valider_nombre(msg_saisie, val_min, val_max):
    valide = False
    while not valide:
        try:
            nombre = float(input(msg_saisie))
            if val_min <= nombre <= val_max:
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre {val_min} et {val_max}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre valide.")
    return nombre


def valider_entier(msg_saisie, val_min, val_max):
    valide = False
    while not valide:
        try:
            nombre = int(input(msg_saisie))
            if val_min <= nombre <= val_max:
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre {val_min} et {val_max}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre entier.")
    return nombre

