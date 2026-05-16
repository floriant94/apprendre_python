# Exercice 1
# Afficher les nombres de 1 à 10
for i in range(11):
	print(i)


# Exercice 2
# Afficher "Bonjour" 5 fois
for i in range(5):
	print("Bojour")


# Exercice 3
# Afficher les nombres pairs de 0 à 20
# for i in range(0,20,2):
#     print(i)
for i in range(0,20):
	if i%2==0:
		print(f"{i} est un nombre pair")

# Exercice 4
# Demander un nombre et afficher sa table de multiplication
j=int(input("Donner un nombre: "))
for i in range(13):
	print(f"{i}*{j}={i*j}")


# Exercice 5:
# Demander un mot de passe jusqu’à ce qu’il soit correct :
motDePasse=""
while motDePasse != "python123":
    motDePasse = input("Mot mot de passe: ")
print("Accès autorisé")


# Mini-projet:
# Demande un nombre
# Affiche la somme de 1 jusqu’à ce nombre
total = 0
n = int(input("Donne un nombre: "))
for i in range(1, n+1):
  total +=i
print(f"La somme totale est : {total}")


# MINI-PROJET 2

# Demande un nombre
n = int(input("Donne un nombre: "))

# Nombres pairs
print("Nombres pairs :")
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)

# Nombres impairs
print("Nombres impairs :")
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i)

# 🔹 Somme
total = 0
for i in range(1, n + 1):
    total += i
print(f"La somme totale est : {total}")

# Table de multiplication
print(f"Table de multiplication de {n} :")
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")