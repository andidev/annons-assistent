# Annons-assistent fas 2: Tradera och frakt — design

Bygger vidare på [fas 1-designen](2026-12-12-annonsassistent-design.md). Det som inte sägs här
gäller som i fas 1.

## Syfte

Fas 1 lägger upp annonser på Blocket med bara hämtning. Många säljer också, eller hellre, på
Tradera, och där förväntar sig köparna oftast frakt. Fas 2 gör att samma samtal kan sluta i en
ifylld annons på **Blocket, Tradera eller båda**, med **frakt** föreslagen utifrån varans storlek
och fraktbolagens regler.

Verktyget byggs för **en vanlig användare**, inte för en viss person. Vad som är vanligast för
just den användaren (plattform, auktion eller fast pris) frågas första gången och sparas.

## Mål

- Användaren kan välja Blocket, Tradera eller båda för varje annons, med ett sparat standardval.
- Bilder, pris och text tas fram en gång och används på alla valda sajter.
- På Tradera: auktion eller fast pris, med sparat standardval och förslag per vara.
- Frakt föreslås med storlek, fraktsätt och pris, och **varje alternativ har en länk** till
  reglerna, precis som prisjämförelsen har en länk per rad.
- Blocket får också frakt, med samma kunskap.
- **En tidigare annons kan läggas på en annan sajt** ("lägg samma på Tradera") utan att bilder,
  pris och text görs om. Mest användbart när en vara inte sålt på Blocket och användaren vill
  prova Tradera, eller tvärtom.
- Claude stannar före publicering på båda sajterna.

## Icke-mål

- Facebook Marketplace (senare).
- Att boka eller betala frakt. Det gör användaren efter försäljningen, i sajtens eget flöde.
- Att hålla en egen prislista för frakt. Priserna läses live.
- Att hantera en pågående annons (sänka pris, svara köpare, avsluta).

## Anti-mål (misslyckande även om det "fungerar")

- Claude publicerar, startar en auktion, betalar eller väljer betalda tillval.
- Ett fraktpris som kommer från referensfilen och inte från sajten presenteras som aktuellt.
- En fraktstorlek föreslås som varan inte ryms i (då får säljaren betala mellanskillnaden
  eller får paketet tillbaka).
- Tradera-annonsen saknar raden om att betalning sker via Tradera även vid hämtning.
- Användaren får frågor om sådant som redan är sparat (plattform, format, postnummer).

## Användare och miljö

Som i fas 1: Code-fliken i Claude-appen, Claude i Chrome, SnapToCursor, Windows eller macOS,
iPhone eller Android. Användaren loggar in på Tradera själv, på samma sätt som på Blocket.

## Byggsätt

Övervägda sätt:

- **A. Bygga ut skillen `ny-annons` (valt).** Nytt plattformsval i början, nya referensfiler
  för Tradera och frakt, och steg 6 fyller i en eller flera sajter. Bilder, pris och text finns
  på ett ställe, så förbättringar gäller alla sajter. Skillen blir längre, men referensfilerna
  läses bara när de behövs.
- **B. En egen skill för Tradera.** Enkel att läsa för sig, men bilder, pris och text skulle
  finnas på två ställen och "båda sajterna" blir krångligt.
- **C. En skill per steg med en styrande skill ovanpå.** Mest flexibelt, men mycket
  omstrukturering för två sajter. Värt det först när fler sajter kommer.

Användaren valde A.

## Inställningar och tidigare val

**Princip: tidigare val kommer ihåg och föreslås som standard, om det inte finns en anledning
till något annat.** Det gäller alla val användaren gör i flödet, inte bara postnummer och
plattform.

`<Annonser>/installningar.json` sparar det senaste valet för varje sak. Fälten frågas första
gången de behövs, eller sparas när användaren gör ett val, och skrivs över varje gång användaren
väljer något annat:

```json
{
  "postnummer": "12345",
  "adress": "Gatan 1, 123 45 Orten",
  "plattform": "blocket | tradera | båda",
  "tradera_format": "auktion | fast pris",
  "auktionslangd_dagar": 7,
  "frakt": "bara hämtning | skickas",
  "fraktsatt": {"blocket": "…", "tradera": "PostNord Ombud"},
  "textlangd": "kort | mellan | utförlig",
  "huvudbild": "grundfix | suddig | vit"
}
```

Så används de:

- **Föreslå det senaste valet** och nämn det kort i stället för att fråga: "Jag lägger den på
  Blocket och Tradera som vanligt", "Mellanlånga texten är markerad som förslag, som förra
  gången". Användaren kan byta för just den annonsen med ett ord.
- **Avvik bara med ett skäl, och säg skälet.** Exempel: varan är för stor för det fraktsätt som
  användes senast; priserna spretar så auktion passar bättre än fast pris; huvudbilden blev bäst
  utan bakgrundsbyte eftersom modellen missade en del av varan.
- **Sparat val ersätter inte att visa alternativen** där användaren ändå väljer bland förslag
  (de tre texterna och bildvarianterna visas fortfarande, men det senaste valet föreslås).
- **Saknas ett fält** frågar Claude bara efter det fältet.

## Flödet (ändringar mot fas 1)

### 0. Start

Som i fas 1. Dessutom: **plattform** från inställningarna, eller frågas ("Blocket, Tradera
eller båda?"). Frågan ställs tillsammans med postnummerfrågan första gången, så att det blir en
enda fråga.

### 1–3. Bilder, vad är det, bildfix

Som i fas 1. Steg 2 tar också fram **ungefärliga mått och vikt** när de går att hitta (till
exempel tillverkarens uppgifter för den identifierade modellen). De behövs för frakten.

### 4. Pris

Samma jämförelse som i fas 1. Med Tradera vald:

- **Format:** från `tradera_format`, eller frågas första gången. Claude får föreslå det andra
  formatet för en viss vara, med ett skäl (till exempel auktion när slutpriserna spretar, fast
  pris när de ligger samlat).
- **Auktion:** Claude föreslår startpris och längd, utifrån slutpriserna.
- **Fast pris:** Claude föreslår priset, som för Blocket.
- **Båda sajterna:** samma begärda pris på Blocket som fast pris på Tradera, om användaren inte
  säger annat. *(Byggarens fråga, avgjord av Claude:)* Med båda sajterna föreslås **fast pris**
  på Tradera även om standardvalet är auktion, eftersom en auktion med bud inte går att dra
  tillbaka om varan säljs på Blocket. Vill användaren ändå köra auktion säger Claude det en gång:
  "Säljs den på Blocket medan auktionen har bud måste du ändå sälja till högstbjudande på
  Tradera."

### 5. Text

Som i fas 1. På Tradera läggs alltid till sist:

> Betalning sker via Traderas betalning, även vid hämtning. Varan ska vara betald innan den
> hämtas.

Hämtning står alltid med. Frakt står med om användaren valt frakt.

### 5b. Frakt (nytt)

Föreslås utifrån förra valet (`frakt`, `fraktsatt`) och bekräftas i samma fråga som efter bilderna. Utan sparat val frågas det en gång per vara. Väljer användaren
frakt:

1. Claude uppskattar **paketets** storlek och vikt (varan plus kartong och skydd) från bilderna
   och de mått som hittades i steg 2.
2. Claude väljer **storleksklass** enligt `referens/frakt.md`. Både vikt och alla mått ska
   rymmas. Ligger varan nära en gräns, eller går storleken inte att uppskatta, ber Claude
   användaren mäta eller väga.
3. Claude föreslår fraktsätt för varje vald sajt i en tabell med **en länk per rad** till
   reglerna:

   | Sajt | Fraktsätt | Storlek | Pris | Källa |
   | --- | --- | --- | --- | --- |
   | Tradera | PostNord Ombud | Mellan | (läses i formuläret) | länk |

4. **Priset läses i formuläret** när annonsen fylls i, och tabellen uppdateras då. Innan dess
   står det "läses i formuläret", aldrig ett pris från referensfilen. *(Byggarens fråga,
   avgjord av Claude:)* Visar formuläret inget pris före stoppet (till exempel om Blocket frågar
   om frakt först efter BankID), läser Claude priset live på sajtens egen prissida och skriver
   det med källa och datum: "79 kr enligt Blockets prissida 2026-12-12".
5. Användaren godkänner eller ändrar. "Bara hämtning" finns alltid.

### 6. Fyll i annonsen

En sajt i taget, i ordningen Blocket och sedan Tradera. Samma bilder, rubrik, text, skick och
pris. Varje sajt har sin referensfil (`blocket.md`, `tradera.md`). Claude stannar före
publicering på varje sajt:

- **Blocket:** på Förhandsvisa, som i fas 1, nu med frakt om formuläret har det före
  Förhandsvisa (se Lämnas till byggaren).
- **Tradera:** på sista granskningssteget före "Lägg upp" (eller vad knappen heter). Claude
  startar aldrig auktionen. *(Byggarens fråga, avgjord av Claude:)* Kräver Tradera BankID,
  betaluppgifter eller en avgift **före** granskningen, stannar Claude där, som på Blocket.
  Användaren gör det steget själv. Fortsätter formuläret med fält efteråt fyller Claude i resten
  när användaren säger till, och stannar sedan vid granskningen. Syns en avgift säger Claude vad
  den kostar.

Avviker formuläret från referensfilerna, till exempel med en ny storlek eller ett fraktsätt som
försvunnit, säger Claude det kort och följer det som syns på sidan.

### 7. Efteråt

`annons.md` får plattform, format, frakt (fraktsätt, storlek och pris som formuläret visade)
och länkar till båda utkasten. Claude säger vad som återstår på varje sajt.

## Lägg en tidigare annons på en annan sajt (nytt flöde)

Startar **bara när användaren ber om det**, till exempel "lägg skrivaren på Tradera också" eller
"lägg samma på Tradera". Claude föreslår aldrig själv att lägga om en tidigare annons, och en
tidigare annons är aldrig ett förval (principen om tidigare val gäller inte här). Fungerar åt
båda hållen (Blocket → Tradera och Tradera → Blocket).

1. **Fråga vilken annons:** Claude väljer inte själv. Har användaren pekat ut en annons
   entydigt (till exempel "skrivaren" och det finns bara en sådan mapp), bekräfta den med namn.
   Annars visa annonsmapparna i `<Annonser>` (nyast först) utan förval och be användaren välja.
2. **Läs in den:** `annons.md` (rubrik, beskrivning, pris, skick, kategori, frakt, mått, bilder)
   och bilderna i `fixade/` i angiven ordning. Saknas bilderna, säg det och be om nya.
3. **Fyll luckorna:** äldre annonser saknar fält. Claude frågar bara efter det som behövs för den
   nya sajten: format (auktion eller fast pris, från inställningarna), frakt och paketets mått och
   vikt. Kategori och skick översätts till den nya sajtens alternativ.
4. **Priset:** Claude visar det tidigare priset och erbjuder en snabb ny prisjämförelse om
   annonsen är äldre än ungefär två veckor ("Vill du att jag kollar priserna igen?").
5. **Text:** samma beskrivning. På Tradera läggs betalningsraden till; går den till Blocket tas
   den bort.
6. **Fyll i** den nya sajten enligt steg 6 och stanna före publicering.
7. **Uppdatera `annons.md`** med en rad för den nya sajten (datum, pris, format, frakt, utkastets
   länk). Den tidigare sajtens uppgifter står kvar.

### Mallen för annons.md

För att en annons ska gå att läsa in igen har `annons.md` fasta fält som rader `- Fält: värde`
överst, i den här ordningen. Fält som inte är kända utelämnas:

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
- Blocket: <utkast, ifyllt ÅÅÅÅ-MM-DD | länk>
- Tradera: <auktion | fast pris>, <utkast, ifyllt ÅÅÅÅ-MM-DD | länk>

## Beskrivning

<vald beskrivning, utan Tradera-raden>

## Prisjämförelse

<tabellen från prissteget, med länkar>

## Frakt

<fraktabellen, med länkar>
```

Annonser från fas 1 har den äldre mallen. Claude läser det som går och frågar efter resten.

## Frakt: referensfilen

`skills/ny-annons/referens/frakt.md` innehåller **regler, inte priser**:

- Storleksklasser per sajt med maxvikt och maxmått, och minsta tillåtna paket.
- Vilka fraktsätt som finns för vilken storlek.
- Kort om spårning och försäkring när det spelar roll för valet.
- **Källänkar** till varje regel och **datum då den senast kontrollerades**.

Startvärden (kontrolleras och kompletteras när filen skrivs):

- **Blocket:** Litet 5 kg, 35×25×12 cm. Medium 10 kg, 55×40×40 cm. Stort 15 kg, 120×45×45 cm.
  Extra stort 20 kg, samma mått som Stort. Minst 150 g och 14×9×1,5 cm. Källa: Blockets
  hjälpcenter.
- **Tradera:** fraktväljare med storleksklasser. Litet: Instabox, PostNord Brevlåda, PostNord
  Ombud, DSV, DHL. Mellan: Instabox, PostNord Ombud, DSV, DHL. Stort: DSV och DHL. Schenker heter
  numera DSV. Uppgifter om försäkring skiljer sig mellan Traderas sidor och måste kontrolleras.
  Källor: Traderas fraktsida och supportartikeln om fraktväljaren.

## Regler (tillägg)

- Aldrig starta en auktion, publicera, betala eller välja betalda tillval, på någon sajt.
- Tradera-raden om betalning står alltid med.
- Fraktpriser kommer från formuläret. Referensfilen har bara regler.
- Varje föreslaget fraktsätt har en länk till sina regler.
- Sparade val föreslås som standard och frågas inte igen; avvikelser har ett skäl som sägs (se Inställningar och tidigare val).

## Test

- **Spik på Tradera först**, med Anders konto och Anders närvarande, utan att publicera: hela
  formuläret, valet mellan auktion och fast pris, fraktväljaren, bilduppladdningen, var
  granskningssteget ligger och om något kräver BankID eller betalning innan dess. Ett eventuellt
  utkast tas bort efteråt med Anders godkännande.
- **Spik på Blocket-frakt:** var i Blockets flöde frakten väljs.
- Automatiska tester bara för kod som tillkommer (troligen ingen; detta är skilltext).
- Manuell checklista som i fas 1: en annons på bara Tradera (auktion), en på båda (fast pris
  med frakt), en som bara hämtas, och att lägga en tidigare Blocket-annons (till exempel
  skrivaren från fas 1, med gamla mallen) på Tradera.

## Filer

- `skills/ny-annons/SKILL.md`: plattformsval i steg 0, mått i steg 2, steg 5b, steg 6 per sajt,
  ett avsnitt om att lägga en tidigare annons på en annan sajt, och beskrivningen (frontmatter)
  nämner Tradera och "lägg samma på Tradera" så att skillen startar för det också.
- `skills/ny-annons/referens/tradera.md` (ny): formuläret, regler och stopp.
- `skills/ny-annons/referens/frakt.md` (ny): storlekar, fraktsätt, källor, datum.
- `skills/ny-annons/referens/pris.md`: auktion och fast pris.
- `skills/ny-annons/referens/text.md`: Tradera-raden, frakt i texten, den nya mallen för
  `annons.md`.
- `skills/ny-annons/referens/blocket.md`: frakt.
- `tests/test_plugin.py`: de nya referensfilerna länkas och finns.
- `README.md`: Tradera och frakt.
- `docs/manuell-checklista.md`: fas 2-punkter.
- `.claude-plugin/plugin.json`: version 0.3.0.

## Lämnas till byggaren

- Traderas formulär i detalj: fältens ordning, kategorier, skick, auktionslängder,
  reservationspris, hur fraktalternativen väljs. Läses i spiken och skrivs i `tradera.md`.
- Var Blocket frågar om frakt. Ligger det efter Fortsätt (BankID) kan Claude inte fylla i det;
  då säger Claude vilken storlek och vilket fraktsätt användaren ska välja där.
- Exakt formulering av frågorna, så länge varje sparat val bara frågas en gång.
