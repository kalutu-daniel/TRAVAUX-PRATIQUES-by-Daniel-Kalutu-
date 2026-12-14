#boucle for
for nombre in range(1,21):
    print(nombre)

#boucle while
i = 1
while i < 21:
    print(i)
    i += 1
#Table de multiplication
nombre = int(input("Tapez un nombre pour afficher sa table de multiplication : "))
for i in range(1, 11):
    resultat = nombre * i
    print(f"{nombre} x {i} = {resultat}")