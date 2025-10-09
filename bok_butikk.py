import sqlite3

kobling = sqlite3.connect("butikk.db")

c = kobling.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS inventar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tittel TEXT NOT NULL,
    pris REAL,
    antall INTEGER NOT NULL
)     
""")

c.execute("""
CREATE TABLE IF NOT EXISTS salg(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vare_id TEXT NOT NULL,
    dato REAL,
    antall INTEGER NOT NULL
)     
""")

def legg_til_vare():
    tittel = input("Tittel: ")
    pris = input("Pris: ")
    antall = input("Antall: ")
    c.execute("INSERT INTO inventar (tittel,pris,antall) VALUES(?,?,?)", (tittel, pris, antall))
    kobling.commit()

def slett_vare():
    c.execute("SELECT id, tittel FROM inventar")
    rader = c.fetchall()
    for rad in rader:
         print(f"{rad[0]}. {rad[1]}")
    slettes = input("Skriv in id til bok som skal slettes:")
    print(slettes)
    c.execute("DELETE FROM inventar WHERE id = ?", (slettes))
    c.execute("SELECT tittel FROM inventar WHERE id = ?", (slettes))
    boktittel = c.fetchone()
    print(f"{boktittel} slettes")
    kobling.commit()

def vise_lageret():
    c.execute("SELECT id, tittel FROM inventar")
    rader = c.fetchall()
    for rad in rader:
        print(rad)

def registrer_salg():
    c.execute("SELECT * FROM inventar")
    rader = c.fetchall()
    for rad in rader:
        print(rad)
    slettes = input("Skriv in id til bok som skal slettes:")
    c.execute("DELETE FROM inventar WHERE id = ?", (slettes))
    c.execute("SELECT tittel FROM inventar WHERE id = ?", (slettes))
    boktittel = c.fetchone()
    print(f"{boktittel} slettes")
    vare_id = input("Vare_id: ")
    dato = input("Dato: ")
    antall = input("Antall: ")
    c.execute("INSERT INTO salg (vare_id,dato,antall) VALUES(?,?,?)", (vare_id, dato, antall))
    kobling.commit()

inn = ""
while inn != "q":
    print("""
MENY
1. Legg til vare
2. Slett vare
3. Vis lageret
4. Registrer salg
q Avslutt   
""")
    inn = input(":")
    if inn == "1":
        legg_til_vare()
    elif inn == "2":
        slett_vare()
    elif inn == "3":
        vise_lageret()
    elif inn == "4":
        registrer_salg()




# c.execute("INSERT INTO inventar (tittel,pris,antall) VALUES(?,?,?)",("Ringenes Herre", 299.90,70))

# kobling.commit()
# c.execute("SELECT * FROM inventar")
# rader = c.fetchall()
# for rad in rader:
#     print(rad)
