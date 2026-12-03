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

def charger_chanson():
    liste_notes = []
    with open("depart_tp3/chanson.csv") as fichier:
        reader = csv.reader(fichier)
        next(reader)
        for ligne in reader:
            liste_notes.append(ligne)
    return liste_notes


#---------------------------------------------------------------------------------
#CONSTANTE

# print(FREQUENCES["MI4"])
#---------------------------------------------------------------------------------

charger_chanson()
print(charger_chanson())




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
afficher_separateur("-")
print("# | Note | Fréquence | Intensité |  Durée")
afficher_separateur("-")
if choix == 1:
    with open("scores.json", "r", encoding="utf-8") as fichier:
        charger_chanson([1[0]])


afficher_separateur("-")
print("Répartition des notes")








