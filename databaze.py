import sqlite3

spojeni = sqlite3.connect("nakup.db")
spojeni.execute("CREATE TABLE IF NOT EXISTS nakup (nazev TEXT)")

surovina = input("Co koupit? ")
spojeni.execute("INSERT INTO nakup (nazev) VALUES (?)", (surovina,))
spojeni.commit()


for radek in spojeni.execute("SELECT nazev FROM nakup"):
    print(radek[0])

spojeni.close()