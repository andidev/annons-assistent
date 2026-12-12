# Provning: Traderas formulär och Blockets frakt

Datum: 2026-12-12. Provat med Anders konto i Claude i Chrome på Windows. Ingenting publicerades.

## Tradera

**Start:** "Ny annons" i sidhuvudet öppnar ett utkast (`/selling/draft/<id>`) som sparas automatiskt
("Sparar utkast…" / "Utkast är sparat"). Först visas en ruta "Nyhet! Flera annonser i ett svep" –
välj **"Skapa en som vanligt"**.

### Fält

| Fält | Kontroll | Så fylls det i |
| --- | --- | --- |
| Bilder | dold `input[type=file]` med `name="imageInput"`, `multiple`, tar jpeg/png/gif/mp4 | `file_upload` på den inputen. Fungerade med å/ä/ö i sökvägen. Ordningen följer listan. |
| Rubrik | vanlig textruta, max 80 tecken | klicka och skriv |
| Beskrivning | vanlig textruta | klicka och skriv. Radbrytningar fungerar. |
| Kategori | egen lista med **sökruta** | klicka raden "Kategori", skriv sökord i "Sök kategori…", klicka träffen. Träffarna visar hela sökvägen, t.ex. "Trädgård & Växter / Trädgårdsmaskiner / Gräsklippare". |
| Skick | egen lista (syns först när kategori är vald) | klicka och välj: Oanvänt, Mycket gott skick, Gott använt skick, Okej använt skick, Defekt |
| Annonsformat | egen lista | Auktion (standard), Köp nu, Auktion + Köp nu-pris |
| Utropspris / Köp nu-pris | textruta med "kr" | klicka och skriv siffror |
| Avslutas (auktion) | egen väljare med flikarna Datum och Tid | 3–14 dagar, standard 10 dagar. Sluttiden kan väljas. |
| Fler alternativ | egen lista | Reservationspris **+40 kr** (avgift – välj aldrig), Referens/Lagerplats, Donera vinst |
| Leverans | två omkopplare: "Skickas med frakt" och "Hämtas på plats" | klicka omkopplaren |

**Traderas egen AI:** när bilderna laddas upp försöker Tradera skriva rubrik och text själv
(med testbilderna kom "Oops! Vi kunde tyvärr inte skapa text"). Claude skriver alltid över
med den text användaren valt och kontrollerar fälten efteråt.

**Köp nu-annonsen** ligger ute i ungefär två månader (förhandsvisningen visade sluttid 10 feb 2027).

### Frakt

- Första gången frakt slås på visas en ruta om fraktväljaren. Knappen **Fortsätt** godkänner
  Traderas fraktvillkor. **Det gör användaren själv** – Claude klickar inte där.
- Fraktväljaren heter "Ange varans storlek". Säljaren väljer **vikt** och **storlek**; **köparen**
  väljer fraktbolag vid betalningen bland dem säljaren erbjuder (standard: DSV, DHL, DHL Express,
  Instabox, PostNord – ändras med "Ändra").
- Vikter: 50 g, 100 g, 250 g, 500 g, 1, 2, 3, 5, 7, 9, 10, 12, 15, 20 kg ("max"-vikt).
- Storlekar: **Small** max 34×24×7 cm, **Medium** max 60×40×20 cm, **Large** max 40×40×120 cm.
  "Passar inte måtten? Se fler varianter" finns för annat.
- Priset visas som "från X kr" för vald storlek och vikt. Avlästa priser 2026-12-12:

  | Vikt | Small | Medium | Large |
  | --- | --- | --- | --- |
  | 500 g | 49 kr | 49 kr | 49 kr |
  | 2 kg | 59 kr | 59 kr | 72 kr |
  | 10 kg | 69 kr | 69 kr | 109 kr |
  | 20 kg | 79 kr | 79 kr | 149 kr |

  Priserna hör hemma i provningen, inte i `frakt.md`: Claude läser dem i formuläret.
- "Erbjud fri frakt" är en kryssruta. Efter **Spara** visas "Max 2 kg | Medium, från 59 kr,
  Köparen betalar dig för fraktkostnaden".
- Storlekarna skiljer sig från det Traderas hjälpsidor beskrev vid designen (där fanns olika
  fraktsätt per storlek). `frakt.md` ska följa formuläret ovan.
- En gång visades meddelandet "Din fraktregion har ändrats till Internationellt". Det påverkade
  inget synligt i formuläret; Claude nämner det om det dyker upp.

### Hämtning

"Hämtas på plats" fyller automatiskt i kontots adress (här "123 59 FARSTA, Sverige") med en
penna för att ändra. Claude kontrollerar att den stämmer med postnumret i `installningar.json`.

### Stoppunkt

- Längst ner: **Förhandsgranska** och **Publicera**, plus provision ("10 %, minst 3 kr, max 200 kr")
  och "Du kan publicera … 500 annonser/mån utan osåltavgifter".
- **Förhandsgranska** öppnar en ruta med annonsen och knapparna **Redigera** och **Publicera**.
  Här stannar Claude.
- Inget BankID, inga betaluppgifter och ingen avgift krävdes före Publicera. Vad som händer
  efter Publicera har inte provats.

## Blocket

- Formuläret (`/recommerce/create/<id>`) har **inget fraktfält** före Förhandsvisa och Fortsätt.
  Fälten är: bilder, kategori, skick, rubrik, beskrivning, transaktionstyp, pris, postnummer.
- Blockets hjälpsida säger att frakt väljs "när du skapar eller ändrar din annons på Mitt Blocket",
  alltså efter Fortsätt (BankID) eller i efterhand.
- Prissidan visar priser:
  [Vad kostar Frakt med köpskydd?](https://blocket.zendesk.com/hc/sv/articles/22797736727058-Vad-kostar-Frakt-med-k%C3%B6pskydd)
  – avläst 2026-12-12: Litet (5 kg, 35×25×12) paketskåp 39 kr / ombud 40 kr; Medium (10 kg, 55×40×40)
  69 / 70 kr; Stor (15 kg, 120×45×45) ombud 99 kr; Extra stor (20 kg) ombud 179 kr. Köpskyddet
  tillkommer och beror på varans pris.
- Alltså: på Blocket föreslår Claude storlek och anger priset från prissidan med källa och datum,
  och säger att frakten läggs till efter BankID-steget.
