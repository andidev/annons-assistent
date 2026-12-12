# Fyll i annonsen på Tradera

Du fyller i allt och stannar i **Förhandsgranska**. Du startar aldrig en auktion och klickar
aldrig på **Publicera**, betalar inte och väljer inga tillval som kostar (till exempel
reservationspris).

## Gör så här

1. Öppna https://www.tradera.com i en ny flik i Claude i Chrome. Visar sidhuvudet
   **"Logga in"**, be användaren logga in i fliken och vänta. Visas en **cookie-ruta**, be
   användaren svara på den själv.
2. Klicka **Ny annons**. Visas rutan "Flera annonser i ett svep", välj **Skapa en som vanligt**.
   Läs formuläret som det ser ut nu.
3. **Bilder:** ladda upp de valda bilderna från `fixade/` med Claude i Chromes filuppladdning på
   den dolda fil-inputen (`input[type=file][name=imageInput]`), i vald ordning. Den första blir
   huvudbild. Håll varje uppladdning under 10 MB. Nekas en sökväg, se Steg 0 i SKILL.md.
4. **Rubrik och beskrivning:** Tradera försöker ibland skriva egen text från bilderna. Klicka i
   fälten, ersätt det som står där med den valda texten och kontrollera efteråt. Beskrivningen
   slutar alltid med, exakt:

   > Betalning sker via Traderas betalning, även vid hämtning. Varan ska vara betald innan den hämtas.

5. **Kategori:** klicka raden **Kategori**, skriv ett sökord i sökrutan och klicka den träff vars
   sökväg passar varan (t.ex. "Trädgård & Växter / Trädgårdsmaskiner / Gräsklippare"). Läs
   sökvägen som visas efteråt. Spara den som `Kategori Tradera` i `annons.md`.
6. **Skick** (visas när kategorin är vald): välj det som motsvarar Blockets skick:

   | Blocket | Tradera |
   | --- | --- |
   | Nytt skick | Oanvänt |
   | Mycket bra skick | Mycket gott skick |
   | Bra skick | Gott använt skick |
   | Okej skick | Okej använt skick |
   | Funkar inte | Defekt |

7. **Annonsformat:** Auktion, Köp nu eller Auktion + Köp nu-pris, enligt steg 4.
   - **Köp nu:** skriv priset i Köp nu-pris.
   - **Auktion:** skriv startpriset i Utropspris och välj längd under **Avslutas** (3–14 dagar).
   - Under **Fler alternativ**: välj aldrig Reservationspris (det kostar).
8. **Leverans:**
   - **Hämtas på plats** slås alltid på. Tradera fyller i kontots adress; kontrollera att
     postnumret stämmer med inställningarna och säg till om det inte gör det.
   - **Skickas med frakt** slås på om användaren valt frakt. Första gången visas en ruta om
     fraktvillkoren: be användaren klicka **Fortsätt** själv (det godkänner villkoren). I
     "Ange varans storlek" väljer du vikt och storlek enligt [frakt.md](frakt.md) och läser av
     priset ("från … kr"). Klicka **Spara**. Kryssa aldrig i "Erbjud fri frakt" om användaren
     inte bett om det. Uppdatera fraktabellen med priset från formuläret.
9. Fält du inte har svar på: fråga användaren.
10. Läs provisionsraden och säg den kort ("Tradera tar 10 % när den säljs").
11. Klicka **Förhandsgranska** (aldrig Publicera). Kontrollera bilder, rubrik, pris, frakt,
    avhämtning och beskrivning med betalningsraden. Rätta via **Redigera** om något är fel och
    förhandsgranska igen.

**Stanna tidigare** om Tradera kräver **BankID**, betaluppgifter eller en avgift innan
förhandsgranskningen: gör ingenting mer, säg vad som syns (och vad det kostar) och låt användaren
göra det steget själv. Fortsätter formuläret med fält efteråt fyller du i resten när användaren
säger till, och stannar sedan i förhandsgranskningen.

## När du stannar

Säg ungefär:

> Annonsen är ifylld och ligger i förhandsgranskningen på Tradera i Chrome. Titta igenom den.
> När du är nöjd klickar du **Publicera**. Tradera tar provision när varan säljs. Jag har inte
> sett stegen efter Publicera, så läs vad det kostar innan du godkänner något.

Är formatet auktion, säg också att auktionen startar först när användaren publicerar.

## Bra att veta (provat 2026-12-12)

Det här är tips. Sidan kan ha ändrats, så läs den alltid live.

- Formuläret sparar ett **utkast** direkt ("Utkast är sparat"). Avbryter användaren, säg att
  utkastet finns kvar under Mina sidor och kan tas bort där. Ta bara bort det om användaren ber om
  det.
- Inget BankID, inga betaluppgifter och ingen avgift krävdes före Publicera.
- Förhandsgranska öppnar en ruta med knapparna **Redigera** och **Publicera**.
- En Köp nu-annons ligger ute i ungefär två månader.
- Fältens ordning var: Bilder, Rubrik, Beskrivning, Kategori, Skick, Annonsformat, pris,
  Avslutas (auktion), Fler alternativ, Leverans, provision, Förhandsgranska och Publicera.
