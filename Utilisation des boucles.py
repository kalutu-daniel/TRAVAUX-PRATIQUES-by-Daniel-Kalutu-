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