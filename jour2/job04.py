N = int(input("Entrez un nombre entier supérieur à 0 : "))

if N <= 0:
    print("Erreur : le nombre doit être supérieur à 0.")
else:
    for i in range(1, N+1):
        print(f"\nTable de {i} :")
        for j in range(1, 11):  
            print(f"{i} x {j} = {i*j}")