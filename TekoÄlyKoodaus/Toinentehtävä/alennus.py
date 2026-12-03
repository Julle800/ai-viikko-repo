def alennettu_hinta(hinta, ika, jasen):
    if hinta < 0:
        raise ValueError("Hinta ei voi olla negatiivinen")
    if ika < 18 or ika > 65:
        hinta *= 0.8
    elif jasen:
        hinta *= 0.9
    return round(hinta, 2)
