tajni_broj = 47
broj_pokusaja = 0
broj_je_pogoden = False

while not broj_je_pogoden:
    broj = int(input("Pogodi broj: "))
    broj_pokusaja +=1

    if broj < tajni_broj:
        print("Premalen")
    elif broj > tajni_broj:
        print("Prevelik")
    else:
        print(f"pogodio si broj u {broj_pokusaja} pokusaja")
        broj_je_pogoden = True

print("Igra je gotova")

#while koristimo za tipa pogodi broj, izvrsavaj nesto dok se ne izvrsi nesto, boolean facts



