---
name: installera
description: Installerar och kontrollerar allt Annons-assistent behöver (bildverktyg, bakgrundsmodell, SnapToCursor, Claude i Chrome) och avslutar med en provbild från mobilen. Använd när någon vill installera, uppdatera eller felsöka Annons-assistent, eller när ny-annons upptäcker att något saknas.
---

# Installera Annons-assistent

Prata **svenska** hela tiden. Användaren är inte programmerare: förklara kort vad du gör och
varför, i vardagliga ord. Gör allt du kan själv. Det du inte får eller kan göra själv
(godkänna behörigheter, installera appar och webbläsartillägg, logga in, para ihop mobilen)
guidar du användaren genom, ett steg i taget, och väntar tills hen säger att det är klart.

Allt här ska gå att köra flera gånger: hoppa över det som redan fungerar och säg det.

## Sökvägar

Pluginens rot är **två nivåer upp** från den här skillens baskatalog (`…/skills/installera`
→ pluginens rot). Bildverktygen ligger i `<pluginens rot>/bildfix`. Kör dem med:

```
uv run --project "<pluginens rot>/bildfix" bildfix <kommando>
```

## 1. uv (kör Python åt bildverktygen)

Kör `uv --version`.

- Fungerar det: gå vidare.
- Saknas det: säg att du vill installera **uv**, ett litet verktyg som sköter Python åt
  bildverktygen, så att hen inte behöver installera Python själv. Fråga om det är okej, och kör
  sedan:
  - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
  - macOS: `curl -LsSf https://astral.sh/uv/install.sh | sh`

  Efter installationen finns uv kanske inte på PATH. Använd då hela sökvägen:
  `"$USERPROFILE/.local/bin/uv.exe"` i Bash på Windows, `$env:USERPROFILE\.local\bin\uv.exe` i
  PowerShell, `~/.local/bin/uv` på macOS. Säg till användaren att **starta om Claude-appen** när
  installationen är klar (steg 7), så att uv hittas i kommande sessioner.

## 2. Bildverktygen och bakgrundsmodellen

Kör `bildfix kontroll`. Första gången hämtar uv Python och bibliotek; det kan ta en minut.
Svaret är JSON, t.ex. `{"python": "3.12.8", "heic": true, "modell": false}`.

- `heic` false: något gick fel med installationen. Visa felet och kör kommandot igen.
- `modell` false: säg att bakgrundsmodellen (för suddig eller vit bakgrund) är ungefär 170 MB
  och kör `bildfix hamta-modell`. Kör `bildfix kontroll` igen och kontrollera att `modell` är true.

## 3. SnapToCursor (bilder från mobilen)

Pluginen lägger själv till SnapToCursor som MCP-server. Kontrollera att verktyget
`request_photo` finns och att SnapToCursor svarar.

Om verktyget saknas eller inte svarar:
1. Fråga om SnapToCursor är installerat och igång (ikon i menyraden på Mac, i systemfältet på
   Windows).
2. Om inte: guida till https://github.com/andidev/snap-to-cursor/releases/latest och rätt fil
   för datorn (`…_macOS.zip` eller Windows-installationen). Följ README:n där för första start
   (på Mac: **Öppna ändå** under Integritet och säkerhet).
3. Para ihop mobilen: SnapToCursor-ikonen → visa QR-koden → skanna med mobilens kamera, öppna
   sidan och lägg den gärna på hemskärmen. Mobilen ska vara på samma Wi-Fi som datorn.
4. Be användaren starta om Claude-appen så att verktyget laddas, och börja sedan om här.

Har användaren redan lagt till `snaptocursor` manuellt (`claude mcp add …`) blir verktygen
dubbla. Säg att den egna posten kan tas bort, eftersom pluginen har med den.

## 4. Claude i Chrome (fyller i annonsen)

Kontrollera att Claude i Chromes verktyg finns och att en webbläsare är ansluten.

Om inte: be användaren installera tillägget **Claude** i Google Chrome från Chrome Web Store,
logga in i tillägget med samma Claude-konto och ansluta det. Finns flera webbläsare, låt
användaren välja den hen använder till Blocket och Tradera.

Be användaren gå till blocket.se (och tradera.com, om hen säljer där) i den webbläsaren och
**logga in**, och själv svara på eventuella cookie-rutor. Klicka aldrig i cookie-rutor eller inloggning åt användaren.

## 5. Provbild

Anropa `request_photo` med uppmaningen **"Provbild: ta en bild på vad som helst"**. När bilden
kommer: säg vad du ser på den, så att användaren vet att det fungerar.

## 6. Annonsmappen

Skapa mappen `Annonser` i användarens hemkatalog om den inte finns (`~/Annonser`, på Windows
`C:\Users\<namn>\Annonser`). Där hamnar bilder och annonser, och Claude behöver få läsa den för
att kunna ladda upp bilderna till Blocket.

## 7. Klart

Sammanfatta kort vad som är klart och vad (om något) som återstår. Installerades uv i steg 1,
be användaren starta om Claude-appen en gång. Säg hur man börjar:

> När du vill sälja något: starta en ny session i Code-fliken och välj mappen **Annonser** som
> mapp. Säg sedan **"Jag vill lägga upp en ny annons"**.
