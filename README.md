# Annons-assistent

En Claude-plugin som hjälper dig lägga upp annonser på Blocket, Tradera eller båda i ett samtal
på svenska. Claude ber om bilder via mobilen med
[SnapToCursor](https://github.com/andidev/snap-to-cursor), fixar bilderna, tar reda på vad
saken är, tar fram priser, föreslår frakt med länkar till reglerna, skriver annonstexten och
fyller i annonsen. Claude kommer ihåg dina val (sajt, auktion eller fast pris, frakt) och
föreslår dem nästa gång. Du granskar och
publicerar själv.

> **Under provning.** Blocket och Tradera fungerar. Se
> [designen](docs/superpowers/specs/2026-12-12-annonsassistent-design.md) och
> [fas 2: Tradera och frakt](docs/superpowers/specs/2026-12-12-fas-2-tradera-frakt-design.md).

## Det här behöver du

- En dator med Windows eller macOS och Claude-appen (Code-fliken).
- Google Chrome.
- En mobil (iPhone eller Android) på samma Wi-Fi som datorn.

## Installera

Öppna Claude-appen, gå till **Code**-fliken och klistra in den här prompten:

```text
Installera Annons-assistent från https://github.com/andidev/annons-assistent åt mig.
Följ "Installationsinstruktioner för Claude" i repots README. Prata svenska med mig.
Gör allt du kan själv och guida mig steg för steg genom det jag måste göra själv:
SnapToCursor och mobilen, Claude i Chrome och inloggning på Blocket och Tradera.
Avsluta med att be om en provbild från mobilen så att vi vet att allt fungerar.
```

Samma prompt fungerar för att uppdatera.

## Installationsinstruktioner för Claude

Till Claude, när någon klistrat in prompten ovan. Prata svenska och förklara enkelt.

1. **Installera pluginen.** Det här repot är både plugin och marketplace. Kör eller be
   användaren skriva in, ett kommando i taget, i Code-fliken:
   ```text
   /plugin marketplace add andidev/annons-assistent
   /plugin install annons-assistent@annons-assistent
   ```
   Är den redan installerad: uppdatera i stället med
   `/plugin marketplace update annons-assistent`. Be användaren starta om Claude-appen
   om pluginens skills inte syns efteråt.
2. **Kör skillen `annons-assistent:installera`.** Den installerar bildverktygen och
   bakgrundsmodellen och kontrollerar SnapToCursor, Claude i Chrome och mobilen. Den avslutar
   med en provbild.

## Använda

Starta en ny session i Code-fliken och välj mappen **Annonser** i din hemkatalog (installationen
skapar den). Säg sedan till exempel:

```text
Jag vill lägga upp en ny annons.
```

Claude leder dig genom bilder, pris, frakt och text och fyller i annonsen på Blocket, Tradera
eller båda. Claude publicerar aldrig, startar aldrig en auktion och betalar aldrig något: det
gör du själv när du granskat.

Vill du lägga en annons du redan gjort på den andra sajten, säg det:

```text
Lägg skrivaren på Tradera också.
```
