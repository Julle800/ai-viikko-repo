# Aja tämä tiedosto samassa kansiossa kuin alennus.py:
#   python T2_testit.py
from alennus import alennettu_hinta

testit = [
    # (hinta, ika, jasen, odotettu tulos, selitys)
    (100, 30, False, 100.00, "tavallinen asiakas, ei alennusta"),
    (100, 30, True, 90.00, "jäsen saa 10 %"),
    (100, 17, False, 80.00, "alle 18-vuotias saa 20 %"),
    (100, 66, False, 80.00, "yli 65-vuotias saa 20 %"),
    (100, 18, False, 100.00, "tasan 18-vuotias ei saa ikäalennusta"),
    (100, 65, False, 100.00, "tasan 65-vuotias ei saa ikäalennusta"),
    (100, 17, True, 80.00, "jos kaksi alennusta, otetaan suurempi, ei summata"),
    (19.99, 17, False, 15.99, "tulos pyöristetään kahteen desimaaliin"),
]

virheet = 0
for hinta, ika, jasen, odotettu, selitys in testit:
    try:
        saatu = alennettu_hinta(hinta, ika, jasen)
    except Exception as e:
        saatu = "virhe: " + str(e)
    if saatu == odotettu:
        print("OK     ", selitys)
    else:
        virheet += 1
        print("VIRHE  ", selitys, "| odotettu", odotettu, "| saatu", saatu)

# negatiivisen hinnan pitää antaa ValueError
try:
    alennettu_hinta(-5, 30, False)
    print("VIRHE   negatiivinen hinta ei antanut ValueError-virhettä")
    virheet += 1
except ValueError:
    print("OK      negatiivinen hinta antaa ValueError-virheen")
except Exception as e:
    print("VIRHE   negatiivinen hinta antoi väärän virheen:", type(e).__name__)
    virheet += 1

print()
print("Virheitä yhteensä:", virheet)
