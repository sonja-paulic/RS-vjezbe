#for i in range petlja
#krece od 0 


for redak in range (1, 11):
    ispisRetka = ""
    for stupac in range (1,11):
        umnozak= redak * stupac
        ispisRetka += f"{umnozak:4}"
    print(ispisRetka)