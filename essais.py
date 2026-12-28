# ==> Q1 : Quel est le type de 12, de "12" et de 12.5 ?
print("=====> Q1 :")
print("type 12 : ",type(12))     
print("type '12' : " , type("12"))    
print("type 12.5 : " , type(12.5))    

# ==> Q2 : Demande un nombre et affiche son double.
print("=====> Q2 :")
number = int(input("entrer un number :"))
print(number*2)

#==> Q3 : a vaut 1 et b vaut 2. Échange leurs valeurs.
def change_valeur(a , b) :
    c = a
    a = b 
    b = c 
    print(f"la valeur de a = {a} , et la valeur de b = {b} ")
print("=====> Q3 :")
change_valeur(1 , 2)
