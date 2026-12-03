import sqlite3
from datetime import date

yhteys = sqlite3.connect("kirjasto.db")
yhteys.row_factory = sqlite3.Row


def luo_taulut():
    yhteys.execute("DROP TABLE IF EXISTS kirjat")
    yhteys.execute(
        "CREATE TABLE kirjat ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "nimi TEXT NOT NULL, "
        "kirjoittaja TEXT NOT NULL, "
        "lainassa INTEGER NOT NULL DEFAULT 0, "
        "eraantyy TEXT)"
    )
    yhteys.commit()


def lisaa_kirja(nimi, kirjoittaja):
    yhteys.execute(
        "INSERT INTO kirjat (nimi, kirjoittaja) VALUES (?, ?)",
        (nimi, kirjoittaja),
    )
    yhteys.commit()
 

def hae_kirjat(hakusana):
    sql = "SELECT * FROM kirjat WHERE nimi LIKE ?"
    return yhteys.execute(sql, ("%" + hakusana + "%",)).fetchall()


def lainaa(kirja_id, eraantyy):
    yhteys.execute(
    "UPDATE kirjat SET lainassa = 1, eraantyy = ? WHERE id = ?",
    (eraantyy.isoformat(), kirja_id),
)
yhteys.commit()


def myohastymismaksu(eraantyy, palautettu):
    paivia = (palautettu - eraantyy).days
    if paivia > 0:
        return paivia * 0.50
    return 0


def tulosta(kirjat):
    for k in kirjat:
        tila = "lainassa" if k["lainassa"] else "hyllyssä"
        print(k["id"], k["nimi"], "-", k["kirjoittaja"], "(" + tila + ")")


luo_taulut()
lisaa_kirja("Tuntematon sotilas", "Väinö Linna")
lisaa_kirja("Seitsemän veljestä", "Aleksis Kivi")
lisaa_kirja("Sinuhe egyptiläinen", "Mika Waltari")

print("Haku 'sotilas':")
tulosta(hae_kirjat("sotilas"))

print()
print("Haku, jossa on outo hakusana:")
tulosta(hae_kirjat("zzz' OR 1=1 --"))

lainaa(1, date(2026, 12, 10))
lainaa(1, date(2026, 12, 20))
print()
print("Kirja 1 erääntyy:", yhteys.execute("SELECT eraantyy FROM kirjat WHERE id = 1").fetchone()[0])

print()
print("Myöhästymismaksu, palautus eräpäivänä:", myohastymismaksu(date(2026, 12, 10), date(2026, 12, 10)))
print("Myöhästymismaksu, 4 päivää myöhässä:", myohastymismaksu(date(2026, 12, 10), date(2026, 12, 14)))

yhteys.close()
uusi = sqlite3.connect("kirjasto.db")
maara = uusi.execute("SELECT COUNT(*) FROM kirjat").fetchone()[0]
print()
print("Kirjoja tallessa, kun tietokanta avataan uudelleen:", maara)
uusi.close()
