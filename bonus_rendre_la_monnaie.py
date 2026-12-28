# ==> Rendre la monnaie

rendre = int(input("entrer le rendre : "))
if rendre > 0 :
    if ( rendre // 50 ) >= 1 :
         print("Billets de 50 : " , rendre // 50)
         rendre -= ((rendre // 50) * 50)
    if ( rendre // 20 ) >= 1 :
             print("Billets de 20 : " , rendre // 20)
             rendre -= ((rendre // 20) * 20)
    if ( rendre // 10 ) >= 1 :
             print("Billets de 10 : " , rendre // 10)
             rendre -= ((rendre // 10) * 10)
    if ( rendre // 5 ) >= 1 :
                 print("Billets de 5 : " , rendre // 5)
                 rendre -= ((rendre // 5) * 5)
    if ( rendre // 2 ) >= 1 :
                 print("Billets de 2 : " , rendre // 2)
                 rendre -= ((rendre // 2) * 2)
    print("Billets de 1 : " , rendre)
    
    