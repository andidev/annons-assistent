# Fyll i annonsen på Blocket

Du fyller i allt och stannar på **Förhandsvisa**. Du klickar aldrig på Fortsätt, publicera,
betala eller tillval.

## Gör så här

1. Öppna https://www.blocket.se i en ny flik i Claude i Chrome. Visar sidhuvudet **"Logga in"**,
   be användaren logga in i fliken och vänta. Visas en **cookie-ruta**, be användaren svara på
   den själv.
2. Klicka **Ny annons** → **Torget** (eller det som passar varan). Läs sidan som den ser ut nu.
3. **Bilder:** ladda upp de valda bilderna från `fixade/` med Claude i Chromes filuppladdning
   på sidans fil-fält, i vald ordning. Den första blir huvudbild. Håll varje uppladdning under
   10 MB; ladda upp några bilder i taget om det behövs. Nekas en sökväg, se till att
   annonsmappen är sessionens arbetsmapp (SKILL.md, Steg 0) och försök igen. Fungerar det ändå
   inte, säg till användaren vilka filer hen ska dra in, och i vilken ordning.
4. **Kategorier och skick:** fälten är egna rullgardinslistor som inte går att sätta direkt,
   och att skriva början av alternativet väljer fel när texten har å, ä eller ö. Gör så här
   för varje lista, uppifrån och ned (när en lista väljs dyker nästa nivå upp: Underkategori,
   Produktkategori, Typ, Skick):
   1. **Läs alternativen och valt nummer** med JavaScript. Listorna ligger i shadow DOM, så
      `find` och `read_page` ser dem inte:
      ```js
      const ut = [];
      (function gå(r) { r.querySelectorAll('*').forEach(e => {
        if (e.tagName === 'SELECT') ut.push('[' + e.selectedIndex + '] ' +
          [...e.options].map((o, i) => i + '=' + o.text).join(', '));
        if (e.shadowRoot) gå(e.shadowRoot); }); })(document);
      ut.join('\n')
      ```
   2. **Räkna stegen** från valt nummer till det du vill ha. Klicka på listan, tryck **Down**
      (eller **Up**) så många gånger och sedan **Enter**, i ett och samma `browser_batch`.
   3. **Läs igen** och kontrollera att rätt nummer är valt. Blev det fel, räkna om och gör om.
   4. Visar nästa lista fortfarande alternativ från en tidigare vald kategori: ladda om sidan
      (utkastet är sparat) och läs igen.
5. **Rubrik, beskrivning och pris:** klicka i fältet och skriv. Kontrollera texten efteråt.
6. **Postnummer:** från inställningarna. Blocket fyller i orten själv; kontrollera att den
   stämmer. Frågar sidan efter adress, använd adressen från inställningarna.
7. **Frakt:** formuläret hade inget fraktfält före Förhandsvisa (provat 2026-12-12). Finns ett
   fraktfält nu, fyll i storleken enligt [frakt.md](frakt.md) och läs av priset. Finns det inte:
   läs priset för vald storlek på Blockets prissida (länk i frakt.md) och skriv det i
   fraktabellen som "<pris> enligt Blockets prissida <datum>". Vid stoppet säger du vilken
   storlek användaren ska välja när frakten läggs till efter Fortsätt.
8. Fält du inte har svar på: fråga användaren.
9. Klicka **Förhandsvisa**. Kontrollera att bilder, rubrik, pris, skick, beskrivning och ort
   ser rätt ut. Rätta via **Ändra annonsen** om något är fel.

## När du stannar

Säg ungefär:

> Annonsen är ifylld och ligger på förhandsvisningen i Chrome. Titta igenom den. När du är
> nöjd klickar du **Ändra annonsen** → **Fortsätt**. Blocket ber dig verifiera dig med
> **BankID**. Efter det kan Blocket visa en avgift för annonsen eller erbjuda tillval som
> kostar pengar. Jag har inte sett de stegen, så läs vad det kostar innan du godkänner något.
> Tillvalen behövs inte. Sedan publicerar du.

Har användaren valt frakt, lägg till vilken storlek hen ska välja när Blocket frågar om frakt
(till exempel "Välj Medium – 69 kr enligt Blockets prissida 2026-12-12").

## Bra att veta (provat 2026-12-12)

Det här är tips. Sidan kan ha ändrats, så läs den alltid live.

- Formuläret sparar ett **utkast** direkt när det öppnas. Avbryter användaren, säg att utkastet
  finns under **Mitt Blocket → Mina annonser → Utkast** och kan tas bort där. Ta bara bort det
  om användaren ber om det.
- **Fortsätt** öppnar "Bekräfta din identitet" med BankID, även för verifierade konton.
  **Förhandsvisa** kräver inte BankID.
- Blockets egen "AI-assistent" (förslag på utkast vid minst 3 bilder) används inte. Du har redan
  texten.
- Fältens ordning var: Bilder, Huvudkategori, Underkategori, Produktkategori, Skick,
  Annonsrubrik, Beskrivning, Transaktionstyp (Sälj), Pris, Postnummer.
