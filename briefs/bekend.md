# Al bekend of bewust gelaten (niet opnieuw melden als nieuw; wel tellen)

## Hoort bij de testomgeving, geen fout van de app
- AH-foto's laden niet (ERR_BLOCKED_BY_ORB, 403 van static.ah.nl): AH weigert cloud-adressen.
- sw.js / service worker faalt in de testbrowser.
- Mandje bij PLUS/Jumbo/andere winkels: geen echte winkelmand-link (bewust, #346).
- navigator.share ontbreekt: de testbrowser heeft geen deelmenu; de app gebruikt het wel als het er is.
- Gegevens van eerdere testers op hetzelfde account (oude lijsten, voorraad, handoffs).

## Voorraad: de look ligt vast (Thomas, #545)
- Alles over de getekende koelkast, kast en potjes (scheef, deur, kleur, namen afgebroken in potjes,
  lege koelkast). Tellen, niet fixen.

## Bewust zo
- Bleekselderij = AH Selderij.
- (Opgelost in #601: lepels en potten van één product tellen op in de pot.)
- "Verras me" is alleen een icoon (met schermlezer-naam).
- Merk "Hak" in productnamen.

## Al gefixt in PR #586 (live 72092b5) of op branch claude/bas-ronde6
- Bonus-woorden bij andere winkels (kostenvenster, prijs per kilo, zoeken in aanbiedingen).
- ALDI: app toont AH terwijl lijst ALDI is ("Maak voor AH" doet niets).
- Privacy/voorwaarden openen halverwege.
- "Link plakken" heet nu "Link of foto".
- Pappardelle, Italiaanse kruiden, [GESPONSORD], zoeken met een zin.
- "5 g" op twee regels, 0 g / negatief bij eigen recept, bonuslabel bij recepten.

## Ronde 6 (18 dec): bewust gelaten of niet na te bootsen
- "Weekmenu in één tik" toont sinds 23 december eerst het weekmenu; de lijst maak je daarna zelf (supermarkt#743). Springt hij toch meteen naar het mandje, meld dat dan.
- Kookavonden "3 van 5": klopt als er gerechten op de restjesdag of een niet-kookdag staan.
- Hartjesknop heet "<recept> bewaren als favoriet": het hulpmiddel kortte af.
- Terug uit privacy zet Instellingen bovenaan: niet na te bootsen zonder e2e lokaal; secties onthouden open in localStorage.
- 625 g spek → 2× 300 g: bewust binnen de marge, geen derde pak voor 25 g.
- 29% vs 30%: maaltijdkorting tegenover AH's productlabel.
- Allerhande (AH) als bron bij ALDI: het recept komt echt van Allerhande.
- Half ingevuld eigen recept weg na herladen; terugknop sluit sheet niet: later, eigen taak.
- Babyspinazie "38 stuks" (golf 10, Fatima, ALDI): niet terug te vinden, account leeggemaakt. Let op in golf 7.
- Recepten zonder prijs staan bij "Goedkoopst eerst" bewust achteraan (api/recipes.py sort).
- Grijze streep boven de totaalbalk van Mandje = budgetmeter (bewust neutraal, plan stap 32), geen scrollbalk.
- Sophie golf 10: totaalbalk midden in beeld + uitnodigingskaart half weg, alleen na scroll tot onderaan (4014 px). Niet na te bootsen; andere testers zien de balk goed. LET OP in volgende golven.
- Bospeen -> Jumbo Winterpeen: Jumbo heeft geen bospeen, wortel is goed.
- "Je lijst staat klaar" is de vaste weekkaart zolang de lijst klaar en niet verstuurd is; "Niet nu" per week in localStorage (Gerrit zag wisselend gedrag: testbrowser).
- Dagkiezer toont verlopen dagen als "Voorbij" (niet te kiezen): bewust.
- Kipschnitzel "2 voor 5,00" bij 1 pak: opgelost in #587 (f26beccf), golf 10 draaide ervoor.
- Vlees op weekmenu bij Vegetarisch-account (Lotte): geen waarschuwing; wens, later.
- Prijs p.p. daalt bij meer personen (Anouk golf 3): hele verpakkingen; bewust, geld-tekst -> voor Bas in PR noemen.

## Ronde 6, golf 6-8 (nagekeken 18 dec)
- Wit vlak ~110 px linksboven op Ontdekken/Week (in 15 runs, golf 8: 9 testers): lokaal niet na te maken (Chrome, 393 px, met en zonder splash); niets in de DOM op dat punt. Past bij een nog niet getekende rastertegel van de testbrowser (256 device-px bij DPR ~2,3). Geen app-fout; opnieuw bekijken als een echte gebruiker het meldt.
- Samen afvinken: bestaat niet als gedeelde vinkjes. De afvinklijst (Mandje bij 'Zelf naar de winkel') bewaart vinkjes per telefoon. Brief golf 8 aangepast. Gedeelde vinkjes = nieuwe functie, voorleggen aan Bas.
- Delen/kopiëren lukt niet in de testbrowser (Ahmed, Wim): navigator.share/clipboard ontbreken daar.
- Anouk "iets makkelijks met kip" met Vega aan: Vega kwam uit sessie/instellingen; #588 zegt nu waarom Vega aan staat.
- Prijs per persoon daalt met meer personen: hele pakken (geld, bewust).
- Noor melk verdwijnt: niet na te maken.
- Koelkast woordbreuk / deur buiten beeld: PantryFridge, vergrendeld (akkoord Thomas in #545 nodig).
- Totaalkaart + tabbalk ~200 px op kleine schermen (Ruud, Yara): sticky, bedekt aan het eind niets; ontwerpkeuze. Grijze 'schuifbalk' = budgetmeter (al bekend).
- Golf 9: "2 van 3 kookavonden" bij kookavonden za+zo: gerecht op vrijdag (uit eerdere golf) telt mee (#516, 9). Bewust.
- Golf 9: Eten-venster "doorzichtig" met de pagina erachter: glas zonder blur in de testbrowser; Klaar staat in de footer.
- Golf 9: privacyverklaring noemt Bas, voorwaarden Bas en Thomas (4 testers); privacy noemt alleen AH (Mila). Juridisch: voor Bas (#550).
- Golf 9: "Bonusprijzen t/m 27 december": einddatum van AH zelf (kerst), niet nagerekend.

## Ronde 9 (19 dec, golf 8-10; open punten in supermarkt#619)
- Waarschuwing "je eet vegetarisch" of noten bij een account dat dat niet heeft: voorkeur van een eerdere tester op hetzelfde account.
- Recept "halal" in het weekmenu en 5 gerechten bij 4 kookavonden: gerechten van eerdere testers.
- Traagheid in golf 10 (inloggen 30-40 s, zoeken 10-20 s, "even druk"): acht testers tegelijk; fix in de PR bij #619.
- Knop heet "Aanbiedingen schelen tot" bij Jumbo/andere winkels en "Bonus scheelt tot" bij AH: bewust.

## Ronde 10 (23 dec, alle golven; open punten in supermarkt#702)
- Opgelost en live (supermarkt#705, #728): "Opnieuw" op de afvinklijst klein, "Rest van de week" telt voorbije dag, "1 stuks", dubbele datum in de weekkiezer, schouderham/spek niet herkend bij halal, "[GESPONSORD]", 2 pakken zonder totaalprijs, "Automatisch" afgekapt.
- Prijs op tegel anders dan op receptpagina: tegel rekent met je gewone aantal personen, het recept met het aantal op je week. Top 5 en zoeken volgen de week; de rijen nog niet.
- Panelen zo doorzichtig dat de pagina erdoorheen loopt: glas zonder blur in de testbrowser.
- Golf 8-9, opgelost en live met supermarkt#728: half afgesneden labels op de swipekaart, kookstand na herladen kwijt, "Wissel van product" met actie van deze week bij een lijst van volgende week, "Per maand" zegt bij Jumbo/PLUS dat er geen online mandje is, knop "Naar woensdag" uit zijn vak, "Goedkoopst eerst" na "Meer recepten".
- "Weekmenu in één tik" vult alleen ma t/m vr en kan over het budget gaan: staat open in supermarkt#702.
- "Weekmenu in één tik" herhaalt een gerecht pas na ruim 3 weken en geeft daardoor in januari en eind februari hetzelfde menu: bewust.
- Week opent na herladen op de week die je koos, tot je de app sluit: bewust (supermarkt#447).
- Geen prijs naast "Lijst bijwerken": bewust, de lijst is dan verouderd.
- "Recept delen" toont namen van andere testaccounts: accounts die Bas zelf aanmaakte zien elkaar bewust (supermarkt#228).
- "? g" onder een potje en afgebroken namen in potjes en koelkast: bekend, de look ligt vast (akkoord Thomas nodig).
- Nieuwe lijst met gerechten van voorbije dagen vraagt eerst "al in huis?": zo gebouwd (supermarkt#743).
- Prijs is €2,99 per maand of €28,70 per jaar, aanbieder is ChargeField: klopt (supermarkt#743).
- Koppelfouten (verkeerd product, te grote verpakking) zijn voor supermarkt#703. Meld alleen nieuwe, met recept, winkel en product.
