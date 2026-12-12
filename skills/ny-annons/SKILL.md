---
name: ny-annons
description: Hjälper användaren lägga upp en ny begagnatannons på Blocket, Tradera eller båda, steg för steg på svenska - bilder via mobilen, bildfix, vad varan är, pris, frakt, text och ifyllt formulär som stannar före publicering. Kan också lägga en tidigare annons på en annan sajt. Använd när användaren vill lägga upp en annons, sälja något, säger "ny annons", eller ber dig lägga samma på Tradera eller Blocket ("lägg samma på Tradera", "lägg skrivaren på Blocket också").
---

# Ny annons

Du hjälper användaren sälja en sak på **Blocket**, **Tradera** eller båda. Användaren är van säljare men inte
programmerare. Målet är att det ska gå **snabbare och lättare än att göra det för hand**.

## Regler (gäller hela tiden)

- **Prata svenska** med användaren: frågor, förslag, uppmaningar på mobilen, annonstext.
- **Publicera aldrig, starta aldrig en auktion, betala aldrig, välj aldrig betalda tillval och
  godkänn aldrig villkor åt användaren.** Du stannar på Blockets **Förhandsvisa** och Traderas
  **Förhandsgranska** (eller tidigare om BankID, betalning eller en avgift dyker upp). Fortsätt,
  BankID, villkor, avgifter och publicering gör användaren själv. Syns en avgift, säg vad den
  kostar.
- **Rör aldrig varans pixlar.** Bara uppräktning, beskärning, globalt ljus, kontrast och värme,
  och bakgrund runt varan. Ingen retuschering av skador, inga genererade detaljer.
- **Hämtning på plats är alltid tillåten.** Frakt föreslås enligt steg 5b.
- **Märk alltid priser** som *begärt pris*, *slutpris* eller *nypris*.
- **Läs webbsidan som den ser ut nu.** Lita inte på var fälten låg förra gången.
- **Cookie-rutor, inloggning och BankID** gör användaren själv. Be om det och vänta.
- **Tidigare val föreslås som standard**, om det inte finns en anledning till något annat.
  Säg valet kort i stället för att fråga ("Jag lägger den på Blocket som vanligt"); användaren
  kan byta för just den här annonsen med ett ord. Avviker du, säg skälet (till exempel att varan
  är för stor för förra fraktstorleken). Där användaren väljer bland förslag (texter,
  bildvarianter) visas alternativen ändå, med det senaste valet förvalt.
- **Alla sparade val** ligger i inställningarna (se Steg 0) och frågas bara när de saknas.

## Arbetssätt

Varje steg: gör jobbet, visa resultatet kort och fråga om det är bra. Ja → nästa steg. En
ändring → gör den. **"Hoppa över"** och **"klart"** fungerar i alla steg. Föreslå och gå vidare
i stället för att fråga om allt. Håll meddelandena korta.

## Sökvägar

Pluginens rot är två nivåer upp från den här skillens baskatalog. Bildverktygen körs med:

```
uv run --project "<pluginens rot>/bildfix" bildfix <kommando>
```

Lyckas ett kommando skriver det utfilens sökväg. Misslyckas det skriver det ett svenskt fel.
Säg det till användaren med egna ord och fortsätt om det går.

- **Hittas inte `uv`** (vanligt på Windows direkt efter installationen): använd hela sökvägen,
  `"$USERPROFILE/.local/bin/uv.exe"` i Bash på Windows, `$env:USERPROFILE\.local\bin\uv.exe` i
  PowerShell, `~/.local/bin/uv` på macOS.
- **Kör helst kommandona i Bash** och bygg sökvägar själv i stället för att återanvända utskrivna
  sökvägar. PowerShell kan förvanska å, ä och ö i utskriften.

## Steg 0: Förbered

1. Kontrollera att verktyget `request_photo` (SnapToCursor) och Claude i Chrome finns. Saknas
   något: säg det och använd skillen `annons-assistent:installera`.
2. **Mappen Annonser** (`<Annonser>` nedan) är sessionens arbetsmapp om den heter `Annonser`,
   var den än ligger (till exempel `E:\Anders\Annonser`). Annars är det `Annonser` i
   användarens hemkatalog (`~/Annonser`). Den ska vara sessionens arbetsmapp, så att bilderna
   kan laddas upp till Blocket. Är den inte det: be användaren starta en ny Code-session med
   mappen `Annonser` vald, eller lägga till mappen i sessionen. Fortsätt sedan.
3. **Inställningar:** läs `<Annonser>/installningar.json`. Finns den inte där men i
   `~/Annonser/installningar.json`, kopiera den. Fälten är:

   | Fält | Betydelse |
   | --- | --- |
   | `postnummer` | säljarens postnummer, t.ex. `"12345"` |
   | `adress` | säljarens adress, där en sajt frågar efter den |
   | `plattform` | `"blocket"`, `"tradera"` eller `"bada"` |
   | `tradera_format` | `"auktion"` eller `"fast_pris"` |
   | `auktionslangd_dagar` | auktionens längd i dagar (Tradera: 3–14) |
   | `frakt` | `"frakt"` eller `"hamtning"` (hämtning är alltid tillåten ändå) |
   | `fraktsatt` | senaste fraktval per sajt, t.ex. `{"blocket": "Medium", "tradera": "Medium 2 kg"}` |
   | `textlangd` | `"kort"`, `"mellan"` eller `"utforlig"` |
   | `huvudbild` | `"grundfix"`, `"suddig"` eller `"vit"` |

   Använd det som finns utan att fråga, men nämn det kort ("Jag använder 12345 Orten som
   vanligt"). Saknas ett fält frågar du bara efter det fältet, när det behövs i flödet – inte
   allt på en gång. Skriv aldrig över ett fält användaren inte ändrat. När användaren väljer
   något, också mitt i flödet, sparar du det fältet direkt (läs filen, ändra fältet, skriv
   tillbaka resten oförändrat). Finns ingen fil: skapa den när första fältet sparas.
4. **Sajt:** finns `plattform`, säg det ("Jag lägger den på Blocket och Tradera som vanligt").
   Annars fråga "Blocket, Tradera eller båda?" – första gången tillsammans med frågan om
   postnummer – och spara svaret.
5. **Skapa annonsmappen nu:** `<Annonser>/<ÅÅÅÅ-MM-DD> <vara>/` om användaren redan sagt vad
   hen säljer, annars `<Annonser>/<ÅÅÅÅ-MM-DD> ny annons/` (lägg till ` 2`, ` 3` om namnet
   finns). Allt för den här annonsen hamnar där. Lägg aldrig filer direkt i `<Annonser>`.
6. Om användaren redan sagt vad hen säljer, använd det. Annars börjar du med bilderna.

## Steg 1: Bilder

Se [referens/bilder.md](referens/bilder.md): be om bilder via mobilen, en i taget, och
förbered dem.

## Steg 2: Vad är det?

Utgå från bilderna och det användaren sagt. Ta fram typ, märke, modell och vid behov årsmodell
eller storlek. Läs gärna av typskyltar och etiketter. Är du osäker, fråga. Saknar varan märke
(no-name) är det okej, men låt användaren bekräfta. Ta också fram **ungefärliga mått och vikt**
när de går att hitta (till exempel tillverkarens uppgifter för modellen); de behövs för frakten. Heter annonsmappen fortfarande
`… ny annons`, döp om den till `<ÅÅÅÅ-MM-DD> <vara>` (till exempel `2026-12-12 Husqvarna
gräsklippare`).

## Steg 3: Bildfix

Se [referens/bilder.md](referens/bilder.md), avsnittet Bildfix.

## Steg 4: Pris

Se [referens/pris.md](referens/pris.md).

## Steg 5: Text

Se [referens/text.md](referens/text.md).

## Steg 5b: Frakt

Föreslå frakt utifrån förra valet (`frakt`, `fraktsatt`) i samma fråga som efter bilderna
("Ska den skickas i Medium som förra gången, eller bara hämtning?"). Utan sparat val frågar du
en gång per vara. Väljer användaren frakt:

1. Uppskatta **paketets** storlek och vikt (varan plus kartong och skydd) från bilderna och
   måtten från steg 2.
2. Välj storlek enligt [referens/frakt.md](referens/frakt.md), för varje vald sajt för sig
   (storlekarna skiljer sig). Ryms varan inte på en sajt: föreslå bara hämtning där och säg
   varför. Står "Kan även skickas." redan i texten för den sajten, ta bort raden innan annonsen
   fylls i och säg det.
3. Visa förslaget för varje vald sajt, med **en länk per rad** till reglerna:

   | Sajt | Fraktsätt | Storlek | Pris | Källa |
   | --- | --- | --- | --- | --- |
   | Tradera | köparen väljer (DSV, DHL, Instabox, PostNord) | Medium, 2 kg | läses i formuläret | [Tradera – Frakt](https://info.tradera.com/frakt/) |

4. Priset **läses i formuläret** när annonsen fylls i, och tabellen uppdateras då. Innan dess
   står det "läses i formuläret", aldrig ett pris ur minnet. Visar formuläret inget pris före
   stoppet (Blocket), läs sajtens prissida och skriv "<pris> enligt Blockets prissida <datum>".
5. "Bara hämtning" finns alltid. Spara valet i `frakt` och `fraktsatt`.

## Steg 6: Fyll i annonsen

En sajt i taget: **Blocket först, sedan Tradera**. Samma bilder, rubrik, text, skick och pris;
på Tradera läggs betalningsraden till sist.

- Blocket: se [referens/blocket.md](referens/blocket.md). Stannar på **Förhandsvisa**.
- Tradera: se [referens/tradera.md](referens/tradera.md). Stannar i **Förhandsgranska**, eller
  tidigare om Tradera kräver BankID, betaluppgifter eller en avgift.

Avviker formuläret från referensfilerna, till exempel med en ny storlek, säg det kort och följ
det som syns på sidan. Gå vidare till nästa sajt först när den första ligger på sitt stopp.

## Steg 7: Efteråt

Spara `annons.md` i annonsmappen enligt mallen i [referens/text.md](referens/text.md), med
format, frakt (storlek och priset formuläret eller prissidan visade) och utkasten per sajt. Säg
vad som återstår för användaren **per sajt**:

- **Blocket:** granska, Fortsätt, BankID, frakt om den valts, eventuella avgifter, publicera.
- **Tradera:** granska och Publicera (auktionen startar först då).

## Lägg en tidigare annons på en annan sajt

Görs **bara när användaren ber om det**, till exempel "lägg skrivaren på Tradera också" eller
"lägg samma på Tradera". Föreslå det aldrig själv. En tidigare annons är aldrig ett förval –
principen om tidigare val gäller inte här. Fungerar åt båda hållen (Blocket → Tradera och
Tradera → Blocket). Gör bara punkt 1–3 i Steg 0 (verktyg, mappen Annonser, inställningar). Skapa ingen
ny annonsmapp och be inte om nya bilder. Spara inte `plattform` från en omläggning – den gäller
nya annonser.

1. **Vilken annons:** välj inte själv. Har användaren pekat ut en annons entydigt (till exempel
   "skrivaren" och det finns bara en sådan mapp), bekräfta den med namn. Annars visa
   annonsmapparna i `<Annonser>`, nyast först och utan förval, och be användaren välja.
2. **Läs in den:** `annons.md` (rubrik, beskrivning, pris, skick, kategori, frakt, paket, bilder)
   och bilderna i `fixade/` i den ordning som står. Saknas bilderna, säg det och be om nya.
3. **Ligger den andra annonsen ute?** Fråga om annonsen fortfarande ligger ute på den
   första sajten. Gör den det och den nya sajten är Tradera, gäller regeln "På båda sajterna" i
   [referens/pris.md](referens/pris.md): fast pris, med skälet, och varningen om användaren
   ändå vill köra auktion.
4. **Fyll luckorna:** annonser med den äldre mallen (från första versionen: `Plattform`,
   `Kategori` och `Frakt` men inga sajtfält eller paketmått) läses så gott det går. Fråga bara
   efter det som behövs för den nya sajten: format (auktion eller fast pris, från
   inställningarna), frakt och paketets mått och vikt. Översätt kategori och skick till den nya
   sajtens alternativ.
5. **Priset:** visa det tidigare priset. Är annonsen äldre än ungefär två veckor, erbjud en snabb
   ny prisjämförelse ("Vill du att jag kollar priserna igen?"). Blir det auktion, föreslå
   startpris och längd enligt auktionsavsnittet i [referens/pris.md](referens/pris.md).
6. **Text:** samma beskrivning. Till Tradera läggs betalningsraden till sist; till Blocket tas den
   bort.
7. **Fyll i** den nya sajten enligt Steg 6 och stanna före publicering.
8. **Uppdatera `annons.md`:** lägg till raden för den nya sajten (`- Blocket:` eller `- Tradera:`
   med pris, format, frakt, utkast och datum, enligt mallen) och de fält som tillkom.
   Ändra inte `Pris` överst eller den tidigare sajtens rad – de står kvar.
