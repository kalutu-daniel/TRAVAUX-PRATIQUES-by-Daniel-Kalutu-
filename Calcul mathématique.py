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