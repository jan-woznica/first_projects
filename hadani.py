import random 

tajne = random.randint(1,100)
tip= 0
pokusy= 0
while tip != tajne:
    tip = int(input("Hádej číslo od 1 do 100: "))
    pokusy += 1
    if tip < tajne:
        print("Víc!")
    elif tip > tajne:
        print("Méně!")

print("uhodl jsi!")
print(f"hádal jsi {pokusy} krát")
