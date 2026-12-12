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
4. **Kategorier och skick:** fälten är egna rullgardinslistor som inte går att sätta direkt.
   Klicka på listan, flytta med **piltangenterna** och tryck **Enter**. **Kontrollera alltid
   efteråt** att rätt värde står i fältet. Att skriva början av alternativet valde fel när
   texten hade å, ä eller ö. När en kategori väljs dyker nästa nivå upp (Underkategori,
   Produktkategori, Skick).
5. **Rubrik, beskrivning och pris:** klicka i fältet och skriv. Kontrollera texten efteråt.
6. **Postnummer:** från inställningarna. Blocket fyller i orten själv; kontrollera att den
   stämmer. Frågar sidan efter adress, använd adressen från inställningarna.
7. Fält du inte har svar på: fråga användaren.
8. Klicka **Förhandsvisa**. Kontrollera att bilder, rubrik, pris, skick, beskrivning och ort
   ser rätt ut. Rätta via **Ändra annonsen** om något är fel.

## När du stannar

Säg ungefär:

> Annonsen är ifylld och ligger på förhandsvisningen i Chrome. Titta igenom den. När du är
> nöjd klickar du **Ändra annonsen** → **Fortsätt**. Blocket ber dig verifiera dig med
> **BankID**. Efter det kan Blocket visa en avgift för annonsen eller erbjuda tillval som
> kostar pengar. Jag har inte sett de stegen, så läs vad det kostar innan du godkänner något.
> Tillvalen behövs inte. Sedan publicerar du.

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
