def kysy_luku(kehote, minimi, maksimi):
    """Kysyy lukua kunnes käyttäjä antaa kelvollisen arvon."""
    while True:
        try:
            arvo = float(input(kehote).replace(",", "."))
            if minimi <= arvo <= maksimi:
                return arvo
            print(f"  Anna luku väliltä {minimi}-{maksimi}.")
        except ValueError:
            print("  Anna kelvollinen luku.")


def main():
    print("=== Arvosanalaskuri ===")
    print("Laskee painotetun keskiarvon (esim. opintopisteillä painotettuna).")
    print("Lopeta jättämällä kurssin nimi tyhjäksi.\n")

    kurssit = []
    while True:
        nimi = input("Kurssin nimi: ").strip()
        if not nimi:
            break
        arvosana = kysy_luku("  Arvosana (4-10): ", 4, 10)
        painoarvo = kysy_luku("  Opintopisteet / painoarvo: ", 0.1, 1000)
        kurssit.append((nimi, arvosana, painoarvo))

    if not kurssit:
        print("Ei kursseja, ei keskiarvoa.")
        return

    yhteispainot = sum(p for _, _, p in kurssit)
    painotettu = sum(a * p for _, a, p in kurssit) / yhteispainot
    tavallinen = sum(a for _, a, _ in kurssit) / len(kurssit)

    print("\n--- Yhteenveto ---")
    for nimi, arvosana, painoarvo in kurssit:
        print(f"{nimi:<25} {arvosana:>5.1f}  ({painoarvo:g} op)")
    print("-" * 40)
    print(f"Painotettu keskiarvo: {painotettu:.2f}")
    print(f"Tavallinen keskiarvo: {tavallinen:.2f}")


if __name__ == "__main__":
    main()