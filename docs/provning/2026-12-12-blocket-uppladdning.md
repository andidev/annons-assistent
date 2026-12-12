# Provning: bilduppladdning och ifyllning på Blocket (2026-12-12)

Windows 11, Chrome med Claude i Chrome, Anders konto, Anders närvarande. Ingen annons publicerades.

## Resultat

| Vad | Resultat |
| --- | --- |
| Bilduppladdning via Claude i Chrome (`file_upload` på den dolda fil-inputen) | **Fungerar.** Två JPEG i en mapp med å/ä/ö och mellanslag kom upp i vald ordning. Första bilden blir huvudbild. |
| Rullgardinslistor (Huvudkategori, Underkategori, Produktkategori, Skick) | Är `W-SELECT`-komponenter: `form_input` fungerar **inte**. Klick + tangentbord fungerar. Att skriva början av alternativet valde **fel** när texten hade å/ä/ö ("Gräs" gav "Grillar"); piltangenter + Enter och kontroll av valt värde fungerade. |
| Textfält (rubrik, beskrivning, pris, postnummer) | Klick + skriva fungerar. |
| Postnummer | Blocket fyller i orten själv (12359 → Farsta). Inget adressfält. |
| Frakt | Inget fält på första sidan. |
| Fortsätt | Öppnar **"Bekräfta din identitet" med BankID**, trots att kontot redan är verifierat. |
| Förhandsvisa | Fungerar **utan BankID** och visar hela annonsen. Länkar och knappar är avstängda. |
| Utkast | Sparas direkt när formuläret öppnas (`/recommerce/create/<id>`). Syns under Mina annonser → Utkast; tas bort via ⋯ → Ta bort → "Ta bort utkast" (permanent). |
| Cookie-ruta | Visas första gången i en ny webbläsare. Användaren svarar själv. |
| Blockets egen AI-assistent | Erbjuder utkast vid minst 3 bilder. Används inte. |

## Formulärets ordning (Torget)

Bilder → Huvudkategori → Underkategori → Produktkategori → Skick → Annonsrubrik → Beskrivning →
Transaktionstyp (Sälj/Bortskänkes) → Pris → Postnummer → Förhandsvisa / Fortsätt.

Skick: Nytt skick – helt ny; Mycket bra skick – som ny; Bra skick – varsamt använd; Okej skick –
synligt använd; Funkar inte – kan fixas.

## Slutsatser för fas 1

- Ingen reservplan för bilduppladdning behövs.
- Stopp-punkten blir **Förhandsvisa**: Claude visar förhandsvisningen och lämnar Fortsätt,
  BankID, eventuella paket/avgifter och publicering till användaren.
- Rullgardinslistor väljs med piltangenter och valet kontrolleras alltid efteråt.
- Postnummer (och adress) sparas en gång per användare och återanvänds.
- Okänt än: vad som kommer efter BankID (paket, avgift, frakt). Ses vid slutprovningen.
