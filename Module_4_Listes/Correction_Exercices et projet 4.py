# Exercice 1
# Crée une liste avec 5 nombres
# Affiche tous les éléments

nombres = [1, 3, 14, 6, 38, 100]

for n in nombres:
    print(n)

# Exercice 2
# À partir d’une liste
# Affiche uniquement les nombres impairs

nombres = [1, 3, 14, 6, 38, 100]

for n in nombres:
    if n % 2 != 0:
        print(n)

# Exercice 3
# Calcule la somme des éléments d’une liste

nombres = [1, 3, 14, 6, 38, 100]

print(sum(nombres))

# Exercice 4
# Trouver le plus petit nombre (min)

liste = [1, 3, 14, 6, 0, 100]

print(min(liste))

# Exercice 5 (important)
# Demande 5 nombres
# Stocke-les dans une liste
# Affiche la liste

liste = []

for _ in range(5):
    n = int(input("Donne un nombre: "))
    liste.append(n)

print(liste)


# MINI-PROJET (TOI) :

maListe = [int(input("Nombre: ")) for _ in range(5)]

print("Liste :", maListe)
print("Somme :", sum(maListe))
print("Max :", max(maListe))

print("Pairs :")
for n in maListe:
    if n % 2 == 0:
        print(n)