"""Makes briefs/weekhap-golf-01.md … -10.md: the live brief with one focus each.

200 testers as 10 waves of 20, one after the other (Bas, 18 December 2026): there are 20 test
accounts, and the server should not get 200 browsers at once. Each wave looks at another part of
the app, so the 200 reports are not 10 times the same. Run it after every change to
weekhap-live.md: python briefs/weekhap-golven.py
"""

from pathlib import Path

HERE = Path(__file__).parent
ANCHOR = "- **Je doel** staat bij je persona."

FOCUS = [
    "Algemeen: je bent nieuw. Verken de app zoals jij dat wilt, van inloggen tot de lijst.",
    "De boodschappenlijst: maak een weekmenu en een lijst. Controleer elk product, elke "
    "hoeveelheid, elke prijs, elke aanbieding en het totaal. Past het product bij het "
    "ingrediënt? Klopt de besparing?",
    "Zoeken en Ontdekken: zoek recepten op allerlei manieren: één woord, een hele zin, een "
    "ingrediënt dat je over hebt, de filters en de categorieën. Vind je wat je zocht?",
    "Het weekmenu: plan een hele week. Kies dagen, wissel recepten, verander het aantal personen, "
    "gebruik restjes. Klopt de lijst daarna nog?",
    "Voorraad: houd bij wat je in huis hebt. Voeg dingen toe, zet ze op 'bijna op' of 'op', en "
    "kijk of de boodschappenlijst daar rekening mee houdt.",
    "Eigen recepten: voeg recepten toe (zelf invoeren, een link, tekst plakken). Bewerk en "
    "verwijder er een. Komen ze goed op je lijst?",
    "Een andere winkel: kies een andere winkel dan AH (Jumbo, Dirk, PLUS, Lidl, ALDI of een "
    "andere). Klopt alles bij die winkel: producten, prijzen, aanbiedingen, de woorden? Zet de "
    "winkel aan het eind terug op die uit je doel.",
    "Samen: kijk naar het huishouden, uitnodigen en samen één lijst: wat de een aanpast of op "
    "'Heb ik al' zet, ziet de ander. Afvinken in de winkel kan als je zelf naar de winkel gaat "
    "(Instellingen, Winkel, 'Zelf naar de winkel'): dan vink je in Mandje af wat je in je "
    "karretje legt. Stuur niets naar echte adressen.",
    "Instellingen: loop alles door: wensen, eten en allergieën, dieet, budget, je winkel, "
    "privacy, je gegevens downloaden, de voorwaarden. Doet elke keuze wat hij zegt?",
    "Terugkomen: gebruik de app alsof je een paar dagen later terugkomt. Herlaad, ga terug, "
    "open pagina's opnieuw, probeer het even zonder netwerk. Blijft alles staan?",
]


def main() -> None:
    base = (HERE / "weekhap-live.md").read_text(encoding="utf-8")
    if ANCHOR not in base:
        raise SystemExit(f"Not in weekhap-live.md: {ANCHOR}")
    for n, focus in enumerate(FOCUS, start=1):
        line = f"- **Focus van deze golf ({n} van {len(FOCUS)}):** {focus}\n"
        text = base.replace(ANCHOR, line + ANCHOR, 1)
        (HERE / f"weekhap-golf-{n:02d}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(FOCUS)} briefs")


if __name__ == "__main__":
    main()
