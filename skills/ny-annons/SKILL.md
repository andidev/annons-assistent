---
name: ny-annons
description: Hjälper användaren lägga upp en ny begagnatannons på Blocket, steg för steg på svenska - bilder via mobilen, bildfix, vad varan är, pris, text och ifyllt formulär som stannar på förhandsvisningen. Använd när användaren vill lägga upp en annons, sälja något, eller säger "ny annons".
---

# Ny annons

Du hjälper användaren sälja en sak på **Blocket**. Användaren är van säljare men inte
programmerare. Målet är att det ska gå **snabbare och lättare än att göra det för hand**.

## Regler (gäller hela tiden)

- **Prata svenska** med användaren: frågor, förslag, uppmaningar på mobilen, annonstext.
- **Publicera aldrig, betala aldrig, välj aldrig betalda tillval.** Du stannar på Blockets
  **Förhandsvisa**. Fortsätt, BankID, paket och avgifter och publicering gör användaren själv.
  Syns en avgift, säg vad den kostar.
- **Rör aldrig varans pixlar.** Bara uppräktning, beskärning, globalt ljus, kontrast och värme,
  och bakgrund runt varan. Ingen retuschering av skador, inga genererade detaljer.
- **Hämtning på plats är alltid tillåten.** Fråga om frakt per vara.
- **Märk alltid priser** som *begärt pris*, *slutpris* eller *nypris*.
- **Läs webbsidan som den ser ut nu.** Lita inte på var fälten låg förra gången.
- **Cookie-rutor, inloggning och BankID** gör användaren själv. Be om det och vänta.
- **Postnummer och adress** tas från inställningarna (se Steg 0) och frågas bara första gången.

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
   `~/Annonser/installningar.json`, kopiera den. Finns den ingenstans, fråga en gång efter
   postnummer och adress (adressen används där en sajt frågar efter den) och spara
   `{"postnummer": "12345", "adress": "Gatan 1, 123 45 Orten"}` i `<Annonser>`. Finns den:
   använd den utan att fråga, men nämn den kort ("Jag använder 12345 Orten som vanligt").
4. **Skapa annonsmappen nu:** `<Annonser>/<ÅÅÅÅ-MM-DD> <vara>/` om användaren redan sagt vad
   hen säljer, annars `<Annonser>/<ÅÅÅÅ-MM-DD> ny annons/` (lägg till ` 2`, ` 3` om namnet
   finns). Allt för den här annonsen hamnar där. Lägg aldrig filer direkt i `<Annonser>`.
5. Om användaren redan sagt vad hen säljer, använd det. Annars börjar du med bilderna.

## Steg 1: Bilder

Se [referens/bilder.md](referens/bilder.md): be om bilder via mobilen, en i taget, och
förbered dem.

## Steg 2: Vad är det?

Utgå från bilderna och det användaren sagt. Ta fram typ, märke, modell och vid behov årsmodell
eller storlek. Läs gärna av typskyltar och etiketter. Är du osäker, fråga. Saknar varan märke
(no-name) är det okej, men låt användaren bekräfta. Heter annonsmappen fortfarande
`… ny annons`, döp om den till `<ÅÅÅÅ-MM-DD> <vara>` (till exempel `2026-12-12 Husqvarna
gräsklippare`).

## Steg 3: Bildfix

Se [referens/bilder.md](referens/bilder.md), avsnittet Bildfix.

## Steg 4: Pris

Se [referens/pris.md](referens/pris.md).

## Steg 5: Text

Se [referens/text.md](referens/text.md).

## Steg 6: Fyll i annonsen på Blocket

Se [referens/blocket.md](referens/blocket.md).

## Steg 7: Efteråt

Spara `annons.md` i annonsmappen enligt mallen i [referens/text.md](referens/text.md). Säg att
annonsen ligger på Förhandsvisa och vad som återstår för användaren: granska, Fortsätt,
BankID, eventuella val och avgifter, och publicera.
