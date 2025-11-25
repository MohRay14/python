nom="oasis"
prix=int(2)
quantité=10
print(f"une canette de {nom} sont prix est de {prix}euros il me reste en stock {quantité} canettes")
demande=int(input("Quel quantité voulez-vous ? "))
print(f"vous avez choisis d'avoir {demande}")

print(f"il nous reste {quantité-demande} canette") 
total=prix*demande



print(total*float(1.1))


