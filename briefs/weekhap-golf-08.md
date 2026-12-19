# Weekhap: test de echte app als een nieuwe gebruiker

Lees eerst AGENT_BRIEF.md: de regels en het rapport gelden hier ook. Dit voegt eraan toe:

- **De app:** Weekhap op https://homemeal.io (Nederlands; heet in de app "Homemeal"). Recepten kiezen,
  een weekmenu maken, een boodschappenlijst met echte producten, prijzen en aanbiedingen van je
  eigen supermarkt, en door naar de winkel.
- **Dit is de echte app met echte data.** Prijzen en aanbiedingen zijn van deze week.
- **Inloggen:** met de gebruikersnaam en het wachtwoord onderaan deze opdracht. Maak geen nieuw
  account, gebruik "Log in met Google" niet, en verander het wachtwoord niet.
  Zet de gebruikersnaam en het wachtwoord nergens in je rapport.
- **Kennismaken zonder account:** "Nieuw hier?" op het inlogscherm mag je doorlopen, tot en met de
  voorbeeldweek en de cijfers per jaar. Maak aan het eind geen account: ga terug en log in met je
  eigen account.
- **Dit account is alleen van jou.** Wat er al in staat, komt van een eerdere testronde; ruim het
  gerust op. Kies aan het begin de winkel uit je doel (staat er geen in, laat hem dan staan).
- **Niet doen:** een echt mandje bij een winkel vullen of iets bestellen, een winkelaccount koppelen,
  het account of gegevens verwijderen, uitnodigingen of mails naar echte adressen sturen.
- **Focus van deze golf (8 van 10):** Samen: kijk naar het huishouden, uitnodigen en samen één lijst: wat de een aanpast of op 'Heb ik al' zet, ziet de ander. Afvinken in de winkel kan als je zelf naar de winkel gaat (Instellingen, Winkel, 'Zelf naar de winkel'): dan vink je in Mandje af wat je in je karretje legt. Stuur niets naar echte adressen.
- **Je doel** staat bij je persona. Speel het eerlijk; lukt iets niet, dan is dat een bevinding.
- **Let vooral op:**
  - kloppen prijzen, aanbiedingen en kortingspercentages met de gekozen winkel (een korting die
    niets bespaart, een totaal dat niet optelt, aanbiedingen van een andere winkel)?
  - producten op de lijst die niet passen bij het ingrediënt (verkeerd product gekoppeld);
  - teksten in het Engels, afgekapte of overlappende tekst, knoppen onder de rand of het toetsenbord;
  - na een herlaadactie (`reload`): is je weekmenu en lijst er nog?
- **Niet melden, dit komt door de testbrowser:** op een iPhone of iPad staat in sommige screenshots
  linksboven een wit vlak van ±110 × 110 px (of een klein wit hoekje). Dat zijn doorzichtige pixels
  van de testbrowser (WebKit); de app tekent daar niets wits, en op Android komt het nooit voor.
  Neem nog een screenshot als het tekst bedekt die je wilt lezen.
- **Ook niet melden:** `sw.js load failed` of een andere fout over de service worker in de console op
  een iPhone of iPad. De testbrowser (WebKit zonder scherm) kent geen service workers; op een echte
  iPhone en op Android laadt hij wel.
- **Rapport in het Nederlands.**
- **Nieuw sinds de vorige ronde (19 december).** Kom je er onderweg langs, kijk dan extra goed:
  - zoeken: komt er binnen een paar seconden iets, ook met een typfout ("spageti")?
  - Vega aan bij Ontdekken: staan er alleen vegetarische recepten, ook zonder "vega" in de titel?
  - de knop op de lijst heet nu "Bonus scheelt tot € …": klopt dat met wat je in het blad
    erachter en bij de producten ziet?
  - "Lijst bijwerken" na een wijziging in Week: verandert de lijst meteen, zonder herladen?
  - Voorraad: een potje op "bijna op" zetten of weghalen. Blijft het staan, en kun je weghalen
    ongedaan maken?
  - de prijs per persoon van een gepland recept: dezelfde in de lijst en op de receptpagina?
  - eerder nieuw, nog steeds goed om te bekijken: Engelse recepten bij Eigen recept, de melding
    over wat je wilt vermijden, de Afvinklijst, "Rest van de week" en "1 + 1 gratis".
