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