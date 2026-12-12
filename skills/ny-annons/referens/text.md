# Rubrik, beskrivning och skick

## Rubrik

Börja med rubriken: **märke + modell + det viktigaste**, kort (högst cirka 50 tecken). Till
exempel "Husqvarna LC 140S gräsklippare, självgående".

## Beskrivning

Skriv **tre förslag**, märkta *Kort*, *Mellan* och *Utförlig*. Bygg på bilderna och det
användaren berättat. Hitta inte på egenskaper du inte vet.

- vad det är och viktiga egenskaper (mått, effekt, storlek och så vidare om du vet dem),
- skick, och kända fel eller skador, ärligt,
- vad som ingår,
- sist: **"Kan hämtas i <ort från inställningarna>."** och, om användaren sagt ja till frakt,
  "Kan även skickas."

Förslaget som matchar `textlangd` (kort, mellan eller utförlig) markeras som förvalt. Låt
användaren välja ett förslag och be om ändringar, och spara valet i `textlangd`.

**På Tradera** läggs alltid till sist, exakt:

> Betalning sker via Traderas betalning, även vid hämtning. Varan ska vara betald innan den hämtas.

Raden står bara i Tradera-annonsen, inte på Blocket och inte i `annons.md`.

## Skick

Använd Blockets kategorier och föreslå en utifrån bilderna:

- Nytt skick – helt ny
- Mycket bra skick – som ny
- Bra skick – varsamt använd
- Okej skick – synligt använd
- Funkar inte – kan fixas

## Frakt

Föreslå frakt utifrån `frakt` och `fraktsatt` (se steg 5b i SKILL.md). Utan sparat val frågar du
**en gång** per vara: "Vill du kunna skicka den, eller bara hämtning?" Ställ frågan
tillsammans med de andra frågorna efter bilderna (skick, tillbehör). Hämtning är alltid
tillåten. Svarar användaren inte på just den frågan: skriv bara hämtning, fråga inte igen, och
nämn det en gång när annonsen är ifylld ("Jag skrev bara hämtning, eftersom vi inte pratade om
frakt.").

## Mall för annons.md

Spara i annonsmappen. Fälten överst är rader `- Fält: värde` i den här ordningen, så att
annonsen går att läsa in igen. Utelämna fält som inte är kända:

```markdown
# <Rubrik>

- Datum: <ÅÅÅÅ-MM-DD>
- Pris: <pris> kr
- Skick: <skick enligt Blocket>
- Kategori Blocket: <huvud> / <under> / <produkt>
- Kategori Tradera: <kategori>
- Frakt: <bara hämtning | fraktsätt, storlek>
- Paket: <L×B×H cm, vikt kg>
- Bilder (i ordning): fixade/01-suddig.jpg, fixade/02.jpg, …
- Blocket: <pris> kr, <frakt om den skiljer sig>, <utkast, ifyllt ÅÅÅÅ-MM-DD | länk>
- Tradera: <auktion, utropspris <pris> kr, <dagar> dagar | fast pris <pris> kr>, <frakt om den skiljer sig>, <utkast, ifyllt ÅÅÅÅ-MM-DD | länk>

## Beskrivning

<vald beskrivning, utan Tradera-raden>

## Prisjämförelse

<tabellen från prissteget, med länkar>

## Frakt

<fraktabellen, med länkar>
```
