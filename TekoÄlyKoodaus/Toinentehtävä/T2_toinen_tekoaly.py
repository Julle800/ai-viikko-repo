def alennettu_hinta(hinta, ika, jasen):
    if hinta < 0:
        raise ValueError("Hinta ei voi olla negatiivinen")
    alennus = 0
    if ika < 18 or ika > 65:
        alennus = 20
    elif jasen:
        alennus = 10
    return round(hinta * (100 - alennus) / 100, 2)
