# Tähän kirjoitat omat testisi.
# Aja tämä tiedosto: python T2_omat_testit.py
import importlib

TESTATTAVA = "T2_toinen_tekoaly"

alennettu_hinta = importlib.import_module(TESTATTAVA).alennettu_hinta


def tarkista(hinta, ika, jasen, odotettu, selitys):
    """Yksi testi: funktion tulos pitää olla sama kuin odotettu tulos."""
    try:
        saatu = alennettu_hinta(hinta, ika, jasen)
    except Exception as e:
        saatu = "virhe: " + str(e)
    if saatu == odotettu:
        print("OK     ", selitys)
    else:
        print("VIRHE  ", selitys, "| odotin", odotettu, "| sain", saatu)


def tarkista_virhe(hinta, ika, jasen, selitys):
    """Yksi testi: funktion pitää antaa ValueError-virhe."""
    try:
        alennettu_hinta(hinta, ika, jasen)
        print("VIRHE  ", selitys, "| funktion olisi pitänyt antaa ValueError")
    except ValueError:
        print("OK     ", selitys)
    except Exception as e:
        print("VIRHE  ", selitys, "| väärä virhe:", type(e).__name__)


# Valmis testi 1: tavallinen asiakas ei saa alennusta
tarkista(100, 30, False, 100.00, "tavallinen asiakas")

# Valmis testi 2: jäsen saa 10 % alennuksen, 100 euroa -> 90 euroa
tarkista(100, 30, True, 90.00, "jäsen")

# Valmis testi 3: negatiivinen hinta nostaa ValueError-virheen
tarkista_virhe(-5, 30, False, "negatiivinen hinta")

# Testi 1: lapsi (alle 18 v) -> 20 % alennus
tarkista(100, 10, False, 80.00, "lapsi")

# Testi 2: eläkeläinen (yli 65 v) -> 20 % alennus
tarkista(100, 70, False, 80.00, "eläkeläinen")

# Testi 3: ikä tasan lapsen rajassa (18 v ei saa ikäalennusta)
tarkista(100, 18, False, 100.00, "ikä tasan lapsen rajassa")

# Testi 4: ikä tasan eläkeläisen rajassa (65 v ei saa ikäalennusta)
tarkista(100, 65, False, 100.00, "ikä tasan eläkeläisen rajassa")

# Testi 5: kaksi alennusta -> vain suurempi (20 %) annetaan
tarkista(100, 10, True, 80.00, "kaksi alennusta")

# Testi 6: pyöristys
tarkista(19.99, 10, False, 15.99, "pyöristys")
