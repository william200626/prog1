#auteur: William Levasseur Lafrenière 
#date: 2026-12-01
#description: tp3
#---------------------------------------------------------------------------------
#Import
from utilitaires import lire_entier, lire_texte, afficher_separateur
from donnees_tp3 import FREQUENCES, SILENCE, SILENCE_MAX, NOTES_MIN_SAPIN, CHANSON_DEPART, DUREE_CHANSON_MAX
import csv

#---------------------------------------------------------------------------------
#Fonction

def charger_chanson(liste_notes):
    with open("depart_tp3/chanson.csv") as fichier:
        reader = csv.reader(fichier)
        next(reader)
        for ligne in reader:
            liste_notes.append(ligne)
    return liste_notes

def sauvegarder_chanson(liste_notes):
    with open("depart_tp3/chanson.csv", "w") as fichier:
        writer = csv.writer(fichier)
        for ligne in liste_notes:
            writer.writerow(ligne)
    return liste_notes


def afficher_chanson(liste_notes):
    for i in range(len(liste_notes)):
        print(f"note: {liste_notes[i][0]} intensite: {liste_notes[i][1]} % durée: {liste_notes[i][2]} ms")


def inserer_note(liste_notes):
    notes = []
    position = int(input(f"Position (1 à {len(liste_notes)}) : "))
    note = str(input("Note : "))
    notes.append(note)
    intensite = str(input("Intensité (0 à 100 %) : "))
    notes.append(intensite)
    duree = str(input("Durée (50 à 1000 ms, par pas de 50) : "))
    notes.append(duree)
    liste_notes.insert(position -1, notes)

    return liste_notes

def ajouter_note_fin(liste_notes):
    notes = []
    note = str(input("Note : "))
    notes.append(note)
    intensite = str(input("Intensité (0 à 100 %) : "))
    notes.append(intensite)
    duree = str(input("Durée (50 à 1000 ms, par pas de 50) : "))
    notes.append(duree)
    liste_notes.append(notes)

    return liste_notes
# choix_valides = ("DO", "RE", "MI", "FA", "SO", "LA", "SI", "")

# valide = False
# while not valide:
#     try:
#         choix = int(input("Votre choix (1 à 4) : "))
#         if choix in choix_valides:
#             valide = True
#         else:
#             print("Choix invalide.")
#     except ValueError:
#         print("Ce n'est pas un nombre entier.")

def modifier_note(liste_notes):
    notes = []
    enlever_note = int(input(f"Numéro de la note (1 à {len(liste_notes)}) : "))
    liste_notes.pop(enlever_note)

    note = str(input("Nouvelle note : "))
    notes.append(note)
    intensite = str(input("Intensité (0 à 100 %) : "))
    notes.append(intensite)
    duree = str(input("Durée (50 à 1000 ms, par pas de 50) : "))
    notes.append(duree)
    liste_notes.insert(enlever_note -1, notes)

def supprimer_note(liste_notes):
    enlever_note = int(input(f"Numéro de la note (1 à {len(liste_notes)}) : "))
    liste_notes.pop(enlever_note - 1)    



#---------------------------------------------------------------------------------
#CONSTANTE

# print(FREQUENCES["MI4"])
#-------------------------------------------------------------------------------

liste_notes = []

liste_notes = charger_chanson(liste_notes)

# afficher_chanson(liste_notes)
# inserer_note(liste_notes)
# inserer_note(liste_notes)
# inserer_note(liste_notes)
# inserer_note(liste_notes)

# afficher_chanson(liste_notes)


print("=== Le sapin musical ===")


print("1. Afficher la chanson")
print("2. Ajouter une note à la fin")
print("3. Insérer une note")
print("4. Modifier une note")
print("5. Supprimer une note")
print("6. Exporter pour le sapin")
print("7. Recommencer la chanson")
print("0. Quitter")

choix = lire_entier("Votre choix : ",minimum=0,maximum=7)

if choix == 1:
    afficher_separateur("-")
    print("# | Note | Fréquence | Intensité |  Durée")
    afficher_separateur("-")
    with open("scores.json", "r", encoding="utf-8") as fichier:
        afficher_chanson(liste_notes)
        temps = 0 
        for i in range(len(liste_notes)):
    
            temps += int(liste_notes[i][2])
        afficher_separateur("-")
    print(f"{len(liste_notes)} notes, {temps/1000} s")
    print("")
    print("Répartition des notes")

elif choix == 2:
    ajouter_note_fin(liste_notes)
    print(f"chanson.csv sauvegardé ({len(liste_notes)} notes).")
    

elif choix == 3:
    inserer_note(liste_notes)
    print(f"chanson.csv sauvegardé ({len(liste_notes)} notes).")

elif choix == 4:
    modifier_note(liste_notes)
    print(f"chanson.csv sauvegardé ({len(liste_notes)} notes).")
elif choix == 5:
    supprimer_note(liste_notes)
    print(f"chanson.csv sauvegardé ({len(liste_notes)} notes).")




afficher_chanson(liste_notes)










