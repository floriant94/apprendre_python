# Exercice 1
nb = int(input("Saisir un nombre : "))

if nb > 0:
    print("Positif")
elif nb < 0:
    print("Négatif")
else:
    print("Zéro")


# Exercice 2
moyenne = int(input("Quelle est votre moyenne ? "))

if moyenne >= 10:
    print("Admis")
else:
    print("Échoué")


# Exercice 3
age = int(input("Quel est votre âge ? "))
if age < 0:
    print("Âge invalide")
elif age < 13:
    print("Enfant")
elif age <= 19:
    print("Adolescent")
else:
    print("Adulte")


# Exercice 4
salaire = int(input("Quel est votre salaire ? "))

if salaire < 50000:
    print("Salaire faible")
elif salaire < 100000:
    print("Salaire moyen")
else:
    print("Salaire élevé")


# Mini-projet
nom = input("Quel est ton nom ? ")
age = int(input("Quel est ton âge ? "))

if age < 13:
    categorie = "enfant"
elif 13 <= age <= 19:
    categorie = "adolescent"
else:
    categorie = "adulte"

print(f"Bonjour {nom}, tu es {categorie}.")