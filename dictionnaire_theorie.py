

dictionnaire_chat = {}

liste_chat = [{"nom":"ronron", "age":1},{"nom":"ponpon", "age":3},{"nom":"minou", "age":2}]
#affichage de la liste
# for i in range (len(liste_chat)):
#     print(f"{liste_chat[i]["nom"]} age: {liste_chat[i]["age"]}")

dictionnaire_chat["C1"] = {"nom":"minou", "age":18}
dictionnaire_chat["C2"] = {"nom":"minou", "age":18}
dictionnaire_chat["C3"] = {"nom":"minou", "age":18}


#parcourir
for cle,valeur in dictionnaire_chat.items():
    print(f"Clée: {cle} Valeur: {valeur["nom"]} age: {valeur["age"]}")


for cle in dictionnaire_chat.keys():
    print(f"Clé {cle}")

for valeur in dictionnaire_chat.values():
    print(f"Valeur {valeur}")


#afficher chat preécis
cle_chat = input("inscre numéro chat : ")
print(f"Nom {dictionnaire_chat[cle_chat]["nom"]} age: {valeur[cle_chat]["age"]}")

dictionnaire_animaux = dictionnaire_chat.copy
dictionnaire_chat["C5"] = {"nom":"ponpon", "age": 18}


infodu_chat = dictionnaire_chat["C5"].get("C5")
if(infodu_chat == -1):
    print("chay non trouvé")
else:
    print(f"Nom: {dictionnaire_chat[cle_chat]["nom"]} age: {dictionnaire_chat[cle_chat]["age"]}")


dictionnaire_animaux = sorted(dictionnaire_animaux.item(), reverse=True)

dictionnaire_chat = sorted(dictionnaire_chat.items(), key=lambda paire: paire[2])