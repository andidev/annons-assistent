# Annons-assistent

En Claude-plugin som hjälper dig lägga upp annonser på Blocket (och senare Tradera) i ett samtal
på svenska. Claude ber om bilder via mobilen med
[SnapToCursor](https://github.com/andidev/snap-to-cursor), fixar bilderna, tar reda på vad
saken är, tar fram priser, skriver annonstexten och fyller i annonsen. Du granskar och
publicerar själv.

> **Under utveckling.** Installationen nedan fungerar när första versionen är klar. Se
> [designen](docs/superpowers/specs/2026-12-12-annonsassistent-design.md).

## Det här behöver du

- En dator med Windows eller macOS och Claude-appen (Code-fliken).
- Google Chrome.
- En mobil (iPhone eller Android) på samma Wi-Fi som datorn.

## Installera

Öppna Claude-appen, gå till **Code**-fliken och klistra in den här prompten:

```text
Installera Annons-assistent från https://github.com/andidev/annons-assistent åt mig.
Följ installationsinstruktionerna i repots README och designdokument. Prata svenska med mig.
Gör allt du kan själv och guida mig steg för steg genom det jag måste göra själv:
SnapToCursor och mobilen, Claude i Chrome och inloggning på Blocket.
Avsluta med att be om en provbild från mobilen så att vi vet att allt fungerar.
```

Samma prompt fungerar för att uppdatera.

## Använda

Säg till Claude i Code-fliken, till exempel:

```text
Jag vill lägga upp en ny annons.
```

Claude leder dig genom bilder, pris och text och fyller i annonsen på Blocket. Claude publicerar
aldrig och betalar aldrig något: det gör du själv när du granskat.
