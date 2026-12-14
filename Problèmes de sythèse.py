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