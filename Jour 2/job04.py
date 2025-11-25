N = int(input("Entrez un entier supérieur à 0 : "))
print(N)

for nombre in range(1,N):
    for nombre1 in range(1,11):
        print(nombre*nombre1)
        print(f"[nombre]*[nombre1]={nombre*nombre1}")