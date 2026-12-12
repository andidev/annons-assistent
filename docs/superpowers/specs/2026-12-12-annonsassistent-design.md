# Annonsassistent — design

Källa: ett inspelat samtal 2026-12-12 mellan Anders och hans pappa (transkript i sessionen), plus
beslut i chatten efteråt.

## Syfte

Anders pappa säljer begagnade saker, främst på Blocket, ibland på Tradera. Idag gör han allt för
hand: tar bilder, rätar upp dem i Paint, letar priser (ibland med hjälp av AI), skriver rubrik
och beskrivning och fyller i formuläret på sajten. Det är mycket fram och tillbaka.

Annonsassistenten är en Claude-plugin som tar honom genom hela flödet i ett samtal på svenska.
Han säger ungefär *"Jag vill lägga upp en ny annons"* och Claude leder: ber om bilder via
mobilen, fixar bilderna, tar reda på vad saken är, tar fram priser, skriver texten och fyller i
annonsen på Blocket. Han godkänner varje steg och publicerar själv.

Varför: att lägga upp en annons ska gå snabbare och kräva mindre manuellt jobb, så att han säljer
mer och oftare. Varje manuellt steg som AI:n kan ta över ska den ta över, men han har sista ordet
på allt.

## Mål

- Hela flödet i ett samtal, från "ny annons" till Blockets granska-och-bekräfta-steg.
- All kommunikation med användaren är på svenska: frågor, förslag, uppmaningar på mobilen,
  annonstext. (Krav från Anders.)
- Bilder tas med mobilen via SnapToCursor; Claude föreslår vilka bilder som behövs.
- Bilderna blir mer professionella och säljbara utan att själva varan ändras.
- Prisförslag bygger på verkliga jämförelser med länkar han kan kolla själv.
- Färdig annons ifylld på Blocket, med bilderna uppladdade, och stannar före publicering.

## Icke-mål

- Att publicera annonser. Claude trycker aldrig på publicera/lägg upp/betala.
- Facebook Marketplace (kanske senare; ni var osäkra på hur pålitligt det är).
- Hantering av köpare, meddelanden, frakt eller betalningar efter publicering.
- Förinspelade skript som klickar i sajterna utifrån en fast sidstruktur (se Beslut).
- Ändringar i SnapToCursor-appen.

## Anti-mål (misslyckande även om det "fungerar")

- **AI-förfalskad vara.** Bildförbättring får aldrig ändra själva objektet: inga genererade
  detaljer, ingen retuschering av skador, ingen ny belysning som ändrar hur saken ser ut. Bara
  geometri (räta upp, beskära), globalt ljus/kontrast och bakgrund runt objektet. Varans pixlar
  kommer från originalfotot.
- **Långsammare än för hand.** Varje extra steg (t.ex. bildvarianter) ska gå att hoppa över med
  ett ord. Claude ska föreslå och gå vidare, inte fråga om allt.
- **Felaktig prisbild.** Pågående annonser och begärda priser får aldrig presenteras som
  försäljningspriser.
- **Kostnader han inte valt.** Claude väljer aldrig betalda tillval (lyft, toppannons o.d.) och
  säger alltid vad annonsen kostar innan han går vidare.

## Användare och miljö

- Användare: Anders pappa. Talar svenska, är van att sälja på Blocket och Tradera och har egen
  erfarenhet av priser. Anders använder den också.
- **Datorer:** Windows (pappan) och macOS (Anders). Båda ska fungera fullt ut.
- **Mobiler:** både Android och iPhone. iPhone-bilder kan komma som HEIC, så bildskripten måste
  läsa HEIC (och JPEG/PNG).
- **Installation:** pappan installerar själv genom att klistra in en färdig prompt (står i
  repots README) i Code-fliken. Claude gör det som går och guidar honom genom resten.
- Claude-appen på hans dator, **Code-fliken** (kan köra lokala skript och MCP-servrar).
- **SnapToCursor** installerad på datorn, mobilen parkopplad, MCP-servern tillagd i Claude
  (`request_photo` m.fl., se snap-to-cursor README).
- **Claude i Chrome** (webbläsartillägget) i hans vanliga Chrome, där han redan är inloggad på
  Blocket och Tradera.
- **Python** på datorn för bildskripten.

## Byggsätt

1. **A: Plugin med skill + små bildskript.** *Valt av Anders.* Skillen är instruktioner på
   svenska som styr flödet och reglerna; Python-skript gör bildbehandlingen; SnapToCursor tar
   bilderna och Claude i Chrome fyller i annonsen. Installeras en gång och uppdateras som plugin.
   Kostnad: Python krävs, och bakgrundsmodellen är ~170 MB.
2. B: Bara en skill, inga skript. Snabbast att bygga, men Claude kan inte ändra bilder, så målet
   om professionella bilder faller bort.
3. C: Inbyggt annonsläge i SnapToCursor. Mycket större, gör ett generellt verktyg till
   specialverktyg, och går emot tanken att AI:n styr flödet.

## Flödet

Varje steg: Claude gör jobbet, visar resultatet, användaren godkänner eller ber om ändring, sedan
nästa steg. "Hoppa över" och "klart" fungerar överallt.

### 0. Start
Startas med naturligt språk (*"ny annons"*, *"jag vill sälja …"*) eller ett kommando.
Kontrollerar att SnapToCursor svarar och att Claude i Chrome är anslutet; om inte, förklarar på
svenska vad som saknas och hur man fixar det. Skapar en mapp för annonsen (se Filer).

### 1. Bilder
- Claude ber om första bilden med `request_photo` och en svensk uppmaning som syns på mobilen,
  t.ex. *"Ta en bild på hela varan rakt framifrån"*.
- Efter varje bild tittar Claude på den och föreslår nästa: typskylt/etikett, märkning, skador,
  baksida, tillbehör. Föreslår, kräver inte; han kan avböja eller ta en annan bild.
- Normalt 2–5 bilder. Claude säger när det troligen räcker och frågar om han vill ta fler.
- Är en bild oanvändbar (suddig, för mörk) säger Claude det och ber om en ny.

### 2. Vad är det?
Utifrån bilderna (och det han sagt) tar Claude fram vad varan är: typ, märke, modell, ev.
årsmodell/storlek. Är Claude osäker frågar den. Utan märke (no-name) är okej, men det bekräftas.
Han bekräftar innan Claude går vidare.

### 3. Bildfix
- **Grundfix, alltid föreslagen:** räta upp, beskära, justera ljus/kontrast/vitbalans globalt.
  Claude bestämmer parametrarna genom att titta på bilden; skriptet utför dem.
- **Proffsvarianter, valfria:** suddig bakgrund, eller ljus/vit bakgrund. Objektet maskas ut och
  dess originalpixlar läggs ovanpå den nya bakgrunden.
- Han ser före/efter sida vid sida (och varianterna bredvid varandra) och väljer per bild, eller
  "samma för alla".
- Originalen sparas alltid.
- Om bakgrundsvarianterna visar sig krångliga att få bra flyttas de till fas 2; grundfixen är fas 1.

### 4. Pris
- Claude söker: liknande annonser på Blocket (begärda priser), avslutade auktioner på Tradera
  (faktiska slutpriser), nypris hos butiker om det finns.
- Visar en kort tabell: pris, skick, typ (*begärt pris / slutpris / nypris*), länk.
- Föreslår ett prisintervall och ett pris, med kort motivering.
- Han bestämmer priset; hans egen erfarenhet väger tyngst.

### 5. Text
- **Rubrik** först (märke + modell + det viktigaste).
- **Beskrivning** utifrån bilderna och det han berättat: vad det är, viktiga egenskaper, skick,
  vad som ingår, kända fel.
- **Skick** enligt plattformens kategorier.
- Tre förslag att välja bland (t.ex. kort, mellan, utförlig); han kan be om ändringar.
- Plattformsregler (se Regler) läggs in automatiskt.

### 6. Fyll i annonsen
- Claude öppnar Blockets "lägg in annons" i hans Chrome. Om han inte är inloggad ber Claude
  honom logga in och väntar.
- Claude läser sidan som den ser ut just då och fyller i kategori, rubrik, beskrivning, pris,
  skick och övriga fält, och laddar upp de valda bilderna i vald ordning.
- Fält Claude inte vet (t.ex. frakt för just den här varan) frågar den om.
- Postnummer (och adress där sajten frågar) tas från användarens sparade inställningar.
- Claude stannar på Blockets **Förhandsvisa** (provat 2026-12-12: kräver inte BankID och visar
  hela annonsen), ber honom granska och säger att resten är hans: Fortsätt, BankID, eventuella
  paket/avgifter och publicering. Ber han Claude fortsätta efter BankID gäller samma regler:
  aldrig publicera eller betala, och säg vad det kostar om en avgift syns.
- Rullgardinslistor väljs med klick och piltangenter, och valt värde kontrolleras alltid
  efteråt (att skriva början av ett alternativ med å/ä/ö valde fel vid provningen).
- Cookie-rutor och BankID svarar användaren på själv.

### 7. Efteråt
Annonsens text, pris, bilder och jämförelselänkar sparas i annonsmappen, så att samma annons kan
läggas upp på Tradera senare (*"lägg samma på Tradera"*) utan att göra om allt.

## Regler

- Svenska i allt mot användaren.
- Aldrig publicera, betala, eller välja betalda tillval. Stanna på Förhandsvisa; syns en
  avgift, säg vad det kostar.
- Hämtning på plats är alltid tillåten. Frakt frågas per vara (vissa saker vill han inte skicka).
- **Tradera:** beskrivningen avslutas med att betalning sker via Traderas betalning även vid
  hämtning, och att varan ska vara betald innan den hämtas.
- Bildförbättring rör aldrig varans pixlar (se Anti-mål).
- Prisjämförelser märker alltid begärt pris vs slutpris.
- Sajterna läses live; inga antaganden om var fält ligger från förra gången.

## Beslut

- **Byggsätt A** (Anders).
- **Code-fliken + Claude i Chrome** (Claudes förslag, godkänt av Anders): Chrome eftersom han
  redan är inloggad där; Code-fliken eftersom bildskripten måste köras lokalt.
- **Läsa sidan live istället för fasta skript** (Claudes förslag, godkänt): långsammare per
  annons men slutar inte fungera när Blocket ändrar sin sida.
- **Eget repo** för pluginen, inte i snap-to-cursor (Claudes beslut): det är ett eget verktyg
  som bara använder SnapToCursor (`andidev/annons-assistent`).
- **Annons som kostar pengar** (Claudes beslut): Claude fyller i allt och stannar på Blockets
  granska-/betalningssteg, säger vad det kostar och låter honom välja. Att stanna redan vid
  första avgiftstecknet skulle göra att flödet sällan blir klart, eftersom många privatannonser
  kostar pengar.
- **Om bilduppladdning via Claude i Chrome inte fungerar pålitligt** (Claudes beslut): Claude
  fyller i resten och säger vilka filer han ska dra in och i vilken ordning. Uppladdningen
  provas tidigt i fas 1 så att det blir känt direkt.
- **Bilderna från SnapToCursor:** `request_photo` ger både bilden och filens sökväg, så skripten
  läser originalen direkt. Ingen ändring i SnapToCursor behövs.

- **Publikt repo** (Anders): pluginen installeras direkt från GitHub utan konto.

## Installation

README:n har en prompt som pappan klistrar in i Code-fliken. Claude ska då:
1. Installera pluginen från `andidev/annons-assistent`.
2. Se till att Python och bildskriptens beroenden finns (inkl. bakgrundsmodellen och
   HEIC-stöd), på Windows och macOS.
3. Kolla att SnapToCursor är installerat och kopplat som MCP-server; annars guida honom att
   ladda ner det, para ihop mobilen och lägga till servern.
4. Kolla att Claude i Chrome är anslutet; annars guida honom att installera tillägget.
5. Avsluta med en kort provkörning: be om en bild via mobilen och visa att den kom fram.

Det Claude inte får göra själv (godkänna behörigheter, installera webbläsartillägg, logga in)
gör han, med tydliga instruktioner på svenska. Prompten ska fungera även när den körs igen, så
den också kan användas för att uppdatera.

## Test

- Bildskripten testas automatiskt med testbilder (inkl. HEIC) på Windows och macOS.
- Ifyllningen på Blocket testas med **Anders Blocket-konto**, med Anders närvarande. Testet
  fyller bara i: **ingen annons publiceras under test**, och Claude avbryter/tar bort utkastet
  efteråt om sajten sparat ett.
- Bilduppladdningen via Claude i Chrome provas först av allt i fas 1.

## Faser

1. **Fas 1:** Blocket, hela flödet, grundfix av bilder, bakgrundsvarianter om de blir bra.
2. **Fas 2:** Tradera (inkl. betalningsraden), "lägg samma på Tradera", bakgrundsvarianter om de
   inte hann med i fas 1.
3. Ev. senare: Facebook Marketplace.

## Filer

En mapp per annons, t.ex. `~/Annonser/2026-12-12 Bosch borrmaskin/` med `original/`,
`fixade/` och `annons.md` (text, pris, plattform, länkar, jämförelser).

**Användarens inställningar** (Anders krav 2026-12-12): postnummer och adress frågas första
gången och sparas i `~/Annonser/installningar.json` (`{"postnummer": "…", "adress": "…"}`).
De används sedan alltid utan att frågas igen; Claude nämner kort vilka som används ("Jag
använder 12359 Farsta som vanligt") så att det går att ändra. Det är per användare: pappan och
Anders har var sin fil på sina datorer.

## Lämnas till byggaren

- Pluginens och skillens namn och kommando.
- Hur bildskripten installeras och körs (t.ex. uv för Python-miljön), och vilken
  bakgrundsmodell som används, så länge varans pixlar är oförändrade.
- Hur före/efter visas för användaren i appen.
- Exakt formulering av mobiluppmaningar och svenska texter.
- Hur prissökningen görs (webbsökning, Tradera-sidor via Chrome), inom reglerna ovan.
- Exakt plats för annonsmappen.
