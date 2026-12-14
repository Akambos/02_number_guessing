import random
nombre_secret=random.randint(1,100)
essais=0
print("j'ai choisis un nombre entre 1 et 100")
while True:
    proposition=int(input("devine le nombre :"))
    essais=essais+1
    if proposition== nombre_secret:
        print("BRAvOO!!! tu as trouver en",essais,"essais ")
        break
    elif proposition < nombre_secret:
     print("plus PETIT")
    else:
     print("plus GRAND")
