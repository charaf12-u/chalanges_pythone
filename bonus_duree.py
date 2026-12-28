# ==> Durée
duree = int(input("entrer la duree en secondes : "))
heures = duree // 3600
minutes = (duree % 3600) // 60
secondes = duree % 60

print(f"Durée : {heures}h {minutes}min {secondes}s")
print(duree % 3600)