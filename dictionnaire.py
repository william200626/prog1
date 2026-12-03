

# david = {"nom":"David", "age":18, "resultat":[3,1,1]}
# idris = {"nom":"idris", "age":18, "resultat":[1,1,1]}
# liste_etudiants = []
# liste_etudiants.append(david)
# liste_etudiants.append(idris)


# a = david.get("annee",-1)
# print(f"le nom du monsieur est: {david["nom"]} son age est: {david['age']} et ses résultat sont: {david['resultat']}")

# for etudiant in liste_etudiants:

#     print(etudiant["nom"])

# for i in range(len(liste_etudiants)):
#     print(liste_etudiants[i]["nom"])

#     liste_note = liste_etudiants[i]["resultat"]
#     for note in liste_note:
#         print(note)


# produit = {"nom": "Pomme", "stock": 5}

# produit["stock"] += 1        # La clé existe déjà.
# produit["couleur"] = "rouge"  # On ajoute une clé.
# print(produit)
#------------------------------------------------------------------

# stock = {"pomme": 2, "banane": 1, "poire": 6}

# for cle, valeur in stock.items():
#     print(f"Le fruit est {cle} et la quantité est {valeur}")
# somme = sum(stock.values())
# min = min(stock.values())
# max = max(stock.values())
# quantite = len(stock.values())

# choix = {"pomme","banane","poire"}
# compteur = {}
# for fruit in choix:
#------------------------------------------------------------------
##trier sur quantité
stock = {"poire": 3, "banane": 5, "pomme": 2, "kiwi": 3}

paires = sorted(stock.items(), key=lambda paire: paire[1], reverse=True)
print(paires)

for fruit, quantite in paires:
    print(f"{fruit:<8}{quantite:>3}")
