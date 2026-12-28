# ==> ticket de caisse 

article = input("entrer le nom de l'article : ")
prix = float(input("entrer le prix de l'article : "))
quantite = int(input("entrer le qunatité : "))
remise = int(input("entrer la remise :"))

total = quantite * prix
a = total * 10/100

print(f"{quantite} x {article}")
print("Total   : " , total)
print("Remise  : " , a )
print("À payer : ", total - a )