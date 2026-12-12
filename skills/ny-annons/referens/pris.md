# Pris

Användaren har ofta en egen bild av priset. Din uppgift är att ge underlag och ett förslag.
**Användaren bestämmer.**

## Sök

Sök på varans märke och modell (och liknande modeller om det finns få träffar):

- **Blocket:** liknande annonser. Det är **begärda priser**, inte vad sakerna såldes för.
- **Tradera:** **avslutade** auktioner. Det är **slutpriser**, alltså vad någon faktiskt betalade.
  Pågående auktioner räknas inte som slutpris.
- **Nypris:** vad varan kostar ny i butik, om den fortfarande säljs.

Använd webbsökning, eller Claude i Chrome om du behöver läsa sidorna. Ta med 3–8 relevanta
jämförelser och skippa de som är för olika (annat skick, annan modell, delar).

**Varje rad ska ha en direktlänk till just den annonsen**, inte till sökresultatet. Användaren
vill kunna klicka och se skick och vad som ingick. Sidans text (`get_page_text`) har inga
länkar. Hämta dem på sökresultatsidan i Claude i Chrome med JavaScript:

```js
[...new Map([...document.querySelectorAll('a[href*="/item/"]')]
  .map(a => [a.href.split('?')[0], a.textContent.trim().slice(0, 80)])).entries()]
  .map(([h, t]) => t + ' | ' + h).join('\n')
```

## Visa

En kort tabell:

| Pris | Skick | Typ | Länk |
| --- | --- | --- | --- |
| 1 200 kr | Bra | Slutpris (Tradera, nov 2026) | … |
| 1 800 kr | Mycket bra | Begärt pris (Blocket) | … |
| 3 490 kr | Ny | Nypris (butik) | … |

Föreslå sedan ett **intervall och ett pris** med en mening om varför. Till exempel: "Slutpriserna
ligger på 1 000–1 400 kr för samma skick. Jag föreslår 1 300 kr; det går att sänka sen." Fråga
vilket pris användaren vill ha.

## Tradera: auktion eller fast pris

Bara när Tradera är vald.

- **Format** från `tradera_format`, annars frågar du första gången ("Brukar du köra auktion
  eller fast pris på Tradera?") och sparar svaret. Du får föreslå det andra formatet för en viss
  vara, med ett skäl: auktion när slutpriserna spretar, fast pris när de ligger samlat.
- **Auktion:** föreslå startpris utifrån slutpriserna och längd från `auktionslangd_dagar`
  (Tradera tillåter 3–14 dagar). Starta aldrig auktionen och välj aldrig reservationspris (det
  kostar).
- **Fast pris:** föreslå priset som för Blocket.
- **På båda sajterna:** samma begärda pris på Blocket som fast pris på Tradera, om användaren
  inte säger annat. Föreslå **fast pris** på Tradera även om standardvalet är auktion, och säg
  skälet: en auktion med bud går inte att dra tillbaka om varan säljs på Blocket. Vill användaren
  ändå köra auktion, säg en gång: "Säljs den på Blocket medan auktionen har bud måste du ändå
  sälja till högstbjudande på Tradera." Spara inte det här undantaget som nytt standardformat.

Spara tabellen till `annons.md`.
