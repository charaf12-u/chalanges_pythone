import math

# ==> calcule la distance entre deux points
x1 = int(input(" entrer x1 : "))
y1 = int(input(" entrer y1 : "))
x2 = int(input(" entrer x2 : "))
y2 = int(input(" entrer y2 : "))

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"La distance = {d:.2f}")