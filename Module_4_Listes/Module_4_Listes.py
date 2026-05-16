# Exercice 1
# Crée une liste avec 5 nombres
# Affiche tous les éléments

nombre = [1,3,14,6,38,100]
for n in nombre:
    print(f"Nombre: {n}")

# Exercice 2
# À partir d’une liste
# Affiche uniquement les nombres impairs
Nombre = [1,3,14,6,38,100]
for n in nombre:
    if n%2 != 0:
     print(f"{n} est un nombre pair.")

# Exercice 3
# Calcule la somme des éléments d’une liste
nombre = [1,3,14,6,38,100]
total= 0
for n in nombre:
   total +=n
print(f"La somme totale est: {total}")

# Exercice 4
# Trouver le plus petit nombre (min)
liste = [1,3,14,6,0,100]
minListe = liste[0]
for n in liste:
  if n < minListe:
      minListe = n
print(f"Min: {minListe}")

# Exercice 5 (important)
# Demande 5 nombres
# Stocke-les dans une liste
# Affiche la liste
liste = []
for n in range(5):
 nombres = int(input("Donne un nombre: "))
 liste.append(nombres)
print(f"Liste= {liste}")


# MINI-PROJET (TOI) :
maListe = []
total = 0
for n in range(5):
# Demande 5 nombres
 nombre = int(input("Donne un nombre: "))
# Stocke dans une liste
 maListe.append(nombre)
# Affiche la liste
print(f"Liste= {maListe}")
# Affiche la somme
for i in maListe:
   total += i
print(f"La somme totale est: {total}")
# Affiche le maximum
maxiListe = maListe[0]
for _ in maListe:
  if i > maxiListe:
    maxiListe = i
print(f"Maxi: {maxiListe}")
# Affiche les nombres pairs
for n in maListe:
   if n%2 == 0:
    print(f"{n} est pair.")