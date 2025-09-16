#programa 26
#rubi berenice bernardino vazquez
edad=int(input("proporciona tu edad"))
valor=int(input("proporciona el  valor original de entrada"))
tot1=valor/100
if(edad<12)and(edad>1):
    print("pagaras el 50% de descuento ")
    tot2=(tot1*50)
    print("que seria",tot2)
if(edad<17)and(edad>13):
    print("pagaras el 30% de descuento ")
    tot3= (tot1 * 30)
    total=valor-tot3
    print("que seria", total)
if(edad<59)and(edad>18):
    print("pagaras el 20% de descuento ")
    
    tot4= (tot1 * 20)
    total2=valor-tot4
    print("que seria", total2)
if(edad>=60):
    print("NO TIENES QUE PAGAR")