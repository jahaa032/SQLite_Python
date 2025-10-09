import sqlite3
from datetime import datetime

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
    vare_id INTEGER NOT NULL,
    dato DATE NOT NULL DEFAULT (CURRENT_DATE),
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
    c.execute("SELECT id, tittel, antall, pris FROM inventar")
    rader = c.fetchall()
    for rad in rader:
        print(rad)

def salg():
    vise_lageret()
    vare_id = int(input("Skriv in ID til varen: "))
    antall_salg = int(input("Skriv in hvor mange av varen du vil ha: "))

    c.execute("SELECT antall FROM inventar WHERE id = ?", (vare_id,))
    rad = c.fetchone()

    lager_antall = rad[0]
    if lager_antall < rad[0]:
        print("Denne varen er tom")
        return
    
    c.execute("UPDATE inventar SET antall = antall - ? WHERE id = ?", (vare_id, antall_salg))
    dato = datetime.now()
    c.execute("INSERT INTO salg (vare_id, dato, antall) VALUES (?,?,?)", (vare_id, dato, antall_salg))
    kobling.commit()
    print("Salg registrert")

    # c.execute("SELECT * FROM inventar")
    # rader = c.fetchall()
    # for rad in rader:
    #     print(f"{rad[0]}. {rad[1]}")
    # slettes = input("Skriv in id til bok som skal slettes:")
    # c.execute("DELETE FROM inventar WHERE id = ?", (slettes))
    # c.execute("SELECT tittel FROM inventar WHERE id = ?", (slettes))
    # boktittel = c.fetchone()
    # print(f"{boktittel} slettes")
    # vare_id = input("Vare_id: ")
    # dato = input("Dato: ")
    # antall = input("Antall: ")
    # c.execute("INSERT INTO salg (vare_id,dato,antall) VALUES(?,?,?)", (vare_id, dato, antall))
    # kobling.commit()


    # c.execute("SELECT * FROM inventar")
    # rader = c.fetchall()
    # for rad in rader:
    #     print(f"{rad[0]}.{rad[1]} {rad[3]}")
    # remove = ("Skriv in id til tingen du vil kjøpe")
    # antall = input("Skriv in hvor mange du vil kjøpe: ")
    # c.execute("SELECT tittel FROM inventar WHERE id = ?", (remove)(selg))
    # boktittel = c.fetchone()
    # print(f"{boktittel} slettes")
    # c.execute("INSERT INTO salg (vare_id,dato,antall) VALUES(?,?,?)")



   

def raport():
    c.execute("SELECT * FROM inventar")
    Intekt = ("pris")

inn = ""
while inn != "q":
    print("""
MENY
1. Legg til vare
2. Slett vare
3. Vis lageret
4. salg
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
        salg()




# c.execute("INSERT INTO inventar (tittel,pris,antall) VALUES(?,?,?)",("Ringenes Herre", 299.90,70))

# kobling.commit()
# c.execute("SELECT * FROM inventar")
# rader = c.fetchall()
# for rad in rader:
#     print(rad)



   # vise_lageret()
    # vare_id = int(input("Skriv inn ID på varen du vil selge: "))
    # antall_salg = int(input("Antall som skal selges: "))

    # c.execute("SELECT antall FROM inventar WHERE id = ?", (vare_id,))
    # rad = c.fetchone()

    # lager_antall = rad[0]
    # if lager_antall < antall_salg:
    #     print("Ikke nok på lager.")
    #     return

    # # Oppdater lager og registrer salg
    # c.execute("UPDATE inventar SET antall = antall - ? WHERE id = ?", (antall_salg, vare_id))
    # dato = datetime.now()
    # c.execute("INSERT INTO salg (vare_id, dato, antall) VALUES (?, ?, ?)", (vare_id, dato, antall_salg))
    # kobling.commit()
    # print("Salg registrert!")
