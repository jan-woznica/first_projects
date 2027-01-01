jmeno = input("Jak se jmenuješ? ")
vek = int(input("Kolik ti je let? "))
print(f"Ahoj, {jmeno}! Za 10 let ti bude {vek + 10}.")
print(f"Narodil ses přibližně v roce {2026 - vek}.")

if vek >= 65:
    print("Jsi v důchodu.")
elif vek >= 18: 
    print("Jsi dospělý")
else:
    print("Ještě nejsi dospělý")