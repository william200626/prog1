#auteur: William Levasseur Lafrenière 
#date: 2026-12-01
#description: tp3
#---------------------------------------------------------------------------------
#Import
from utilitaires import lire_entier, lire_texte, afficher_separateur
from donnees_tp3 import FREQUENCES, SILENCE, SILENCE_MAX, NOTES_MIN_SAPIN, CHANSON_DEPART, DUREE_CHANSON_MAX
from pathlib import Path

import csv
import json

#---------------------------------------------------------------------------------
#Fonction

def charger_chanson(liste_notes):
    with open("depart_tp3/chanson.csv") as fichier:
        reader = csv.reader(fichier)
        next(reader)
        for ligne in reader:
            if(valider_notes(ligne[0]) == True):
                if (valider_intensite(ligne[1]) == True):
                    if(valider_nombre(ligne[2]) == True):
                        liste_notes.append(ligne)
                    else:
                        print(f"Ligne {ligne}  ignorée : valeur non numérique (fort).")
                else:
                    print(f"Ligne {ligne} : ignorée : intensité invalide ({(valider_intensite(ligne[1]))})")
            else:
                print(f"Ligne {ligne} ignorée : note invalide ({(valider_notes(ligne[0]))})")

    return liste_notes

def valider_notes(note):
    if note in FREQUENCES:
        return True
    else:
        return False

def valider_nombre(valeur):
    try:
        a = int(valeur)
        return True
    except:
        return False

def valider_intensite(intensite):
    if int(intensite) <= 100 and int(intensite) >= 0:
        return True
    else:
        return False

def sauvegarder_chanson(liste_notes):
    with open(Path(__file__).parent / "chanson.json", "w") as fichier:
        writer = csv.writer(fichier)
        for ligne in liste_notes:
            writer.writerow(ligne)
    return liste_notes


def afficher_chanson(liste_notes):
    for i in range(len(liste_notes)):
        print(f" {i} | {liste_notes[i][0]:<4} | {FREQUENCES[liste_notes[i][0]] :>6} Hz | {liste_notes[i][1]:>7} % |  {liste_notes[i][2]} ms")
        temps = 0 
    for i in range(len(liste_notes)):

        temps += int(liste_notes[i][2])
    afficher_separateur("-")
    print(f"{len(liste_notes)} notes, {temps/1000} s")
    
    print("Répartition des notes")
    print("---------------------")
    print("Note | Nombre")
    print("---------------------")
    compter_note(liste_notes)
    print("---------------------")
    


def compter_note(liste_notes):
    dictionnaire_notes = {}

    for i in range(len(liste_notes)):
        note = liste_notes[i][0]

        if note in dictionnaire_notes:
            dictionnaire_notes[note] += 1
        else:
            dictionnaire_notes[note] = 1 
        
    for note in dictionnaire_notes:
        print(f"{note:<4} | {dictionnaire_notes[note]:>3}")
            
        
        


def ajouter_note_fin(liste_notes):
    notes = []
    notes_valides = (FREQUENCES)
    valide = False
    while not valide:
        try:
            note = str(input("Note : ")).upper()
            if note in notes_valides:
                valide = True
            else:
                print("DO, RE, MI, FA, SO, LA ou SI, suivie de l'octave 4 ou 5 (ou DO6), ou - pour un silence.")
        except ValueError:
            print("DO, RE, MI, FA, SO, LA ou SI, suivie de l'octave 4 ou 5 (ou DO6), ou - pour un silence.")
    notes.append(note)

    valide = False
    while not valide:
        try:
            intensite = int(input("Intensité (0 à 100 %) : "))
            if 0 <= intensite <= 100:
                valide = True
            else:
                print("Erreur : entrez un nombre entre 0 et 100.")
        except ValueError:
            print("Ce n'est pas un nombre entier.")
    notes.append(intensite)

    #TODO
    valide = False
    while not valide:
        try:
            duree = int(input("Durée (50 à 1000 ms, par pas de 50) : "))
            if 50 <= duree <= 1000:
                valide = True
            else:
                print("Erreur : entrez un nombre entre 50 et 1000.")
        except ValueError:
            print("Ce n'est pas un nombre entier.")

    notes.append(duree)
    liste_notes.append(notes)

    return liste_notes




def inserer_note(liste_notes):
    notes = []

    valide = False
    while not valide:
        try:
            position = int(input(f"Position (1 à {len(liste_notes)}) : "))
            if 0 <= position <= len(liste_notes):
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre 0 et {len(liste_notes)}.")
        except ValueError:
            print("Ce n'est pas un nombre entier.")
    notes.append(position)

    note = str(input("Note : ")).upper()
    notes.append(note)
    intensite = str(input("Intensité (0 à 100 %) : "))
    notes.append(intensite)
    duree = str(input("Durée (50 à 1000 ms, par pas de 50) : "))
    notes.append(duree)
    liste_notes.insert(position -1, notes)

    return liste_notes




def modifier_note(liste_notes):
    notes = []
    enlever_note = int(input(f"Numéro de la note (1 à {len(liste_notes)}) : "))
    liste_notes.pop(enlever_note - 1)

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

def exporter_chanson(liste_notes):
    with open(Path(__file__).parent / "chanson.json", "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerows(liste_notes)
        # liste_notes = json.load(fichier)

def recommncer_chanson(liste_notes):
    liste_notes.clear()
    with open("chanson.json", "w", encoding="utf-8") as fichier:
        json.dump(liste_notes, fichier, indent=4, ensure_ascii=False)

    # json.dump(liste_notes, fichier, indent=4, ensure_ascii=False)




#---------------------------------------------------------------------------------
#CONSTANTE

# print(FREQUENCES["MI4"])
#-------------------------------------------------------------------------------

liste_notes = []

liste_notes = charger_chanson(liste_notes)



k = 0
print("=== Le sapin musical ===")

print(f"{len(liste_notes)} notes lues dans chanson.csv")
print("")

print("1. Afficher la chanson")
print("2. Ajouter une note à la fin")
print("3. Insérer une note")
print("4. Modifier une note")
print("5. Supprimer une note")
print("6. Exporter pour le sapin")
print("7. Recommencer la chanson")
print("0. Quitter")


while k == 0:
    choix = lire_entier("Votre choix : ",minimum=0,maximum=7)

    if choix == 1:
        afficher_separateur("-")
        print(" # | Note | Fréquence | Intensité |  Durée")
        afficher_separateur("-")
        with open("scores.json", "r", encoding="utf-8") as fichier:
            afficher_chanson(liste_notes)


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
    elif choix == 6:
        exporter_chanson(liste_notes)
        print(f"chanson.json prêt pour le sapin : copier-le sur la clé USB.")
    elif choix == 7:
        recommncer_chanson(liste_notes)
    elif choix == 0:
        k += 1     

print("Joyeux Noël! 🎄")















