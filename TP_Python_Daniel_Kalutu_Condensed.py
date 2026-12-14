# Question 01

# Variables et Affichage 
nom = str(input("Tapez votre nom : "))
postnom = str(input("Tapez votre postnom : "))
prenom = str(input("Tapez votre prenom : "))
age = int(input("Tapez votre age : "))

#Affichage des informations

print ("Bonjour !")
print (f"je m'apelle {nom} {postnom} {prenom}")
print (f"j'ai {age} ans")

# Question 02

nombre_1 = int(input("Tapez le premier nombre : "))
nombre_2 = int(input("Tapez le deuxieme nombre : "))
somme = nombre_1 + nombre_2
difference = nombre_1 - nombre_2
produit = nombre_1 * nombre_2
if nombre_2 != 0:
    quotient = nombre_1 / nombre_2
else:
    quotient = "indéfini (division par zéro)"
print (f"La somme de {nombre_1} et {nombre_2} est : {somme}")
print (f"La différence de {nombre_1} et {nombre_2} est : {difference}")
print (f"Le produit de {nombre_1} et {nombre_2} est : {produit}")
print (f"Le quotient de {nombre_1} et {nombre_2} est : {quotient}")

# Question 03

age = int(input("Tapez votre age : "))
if age >= 18:
    print("Vous êtes majeur.")
else:
    print ("Vous êtes mineur.")

# Question 04

print ("GESTION DES NOTES")
print ("------------------")

# Saisie des notes

note = float(input("Tapez votre note : "))

# Mentions
if note >= 10 and note <= 20:

    print ("Admis")
elif note < 10:
    print ("Echec")
elif note < 0 or note > 20:
    print ("Note invalide")
else:
    print ("invalide")

# Question 05

#boucle for
for nombre in range(1,21):
    print(nombre)

#boucle while
i = 0
while i < 20:
    print(i)
    i += 2
#Table de multiplication
nombre = int(input("Tapez un nombre pour afficher sa table de multiplication : "))
for i in range(1, 11):
    resultat = nombre * i
    print(f"{nombre} x {i} = {resultat}")

# Question 06

# Nom et Prenom 

nom = str(input("Tapez votre nom : "))
postnom = str(input("Tapez votre postnom : "))

# Notes et verification des notes 
note_1 = float(input("Tapez votre première note : "))
note_2 = float(input("Tapez votre deuxième note : "))
note_3 = float(input("Tapez votre troisième note : "))
while note_1 < 0 or note_1 > 20 or note_2 < 0 or note_2 > 20 or note_3 < 0 or note_3 > 20:
    print ("\n NOTE INVALIDE ")
    print ("\n Veuillez inserer des notes entre 0 et 20 uniquement")
    note_1 = float(input("Tapez votre première note : "))
    note_2 = float(input("Tapez votre deuxième note : "))
    note_3 = float(input("Tapez votre troisième note : "))
# Moyenne
moyenne = (note_1 + note_2 + note_3)/3 
# Afficher la moyenne + le nom
print (f"{nom} {postnom} a une moyenne de {moyenne:2.2f}")
# Admis ou pas 
if moyenne >= 10:
    print ("Felicitations !! vous êtes admis")
else:
    print ("Desolé! vous avez echoué ")