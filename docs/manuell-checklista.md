# Manuell checklista: slutprovning fas 1

Körs på **Windows med en Android-mobil** och på **macOS med en iPhone**, med Anders
Blocket-konto och Anders närvarande. **Ingen annons publiceras.** Skriv resultatet i
`docs/provning/<datum>-slutprovning.md`: ✅, ❌ (med vad som hände) eller – (inte provat).

## Installation (från README:ns prompt, i en ny Code-session)

| # | Krav | Windows | macOS |
| --- | --- | --- | --- |
| I1 | Pluginen installeras via `/plugin marketplace add` + `/plugin install` (notera om Claude kunde köra dem eller om användaren fick skriva dem) | | |
| I2 | uv installeras eller hittas; användaren behövde inte installera Python | | |
| I3 | `bildfix kontroll` visar heic true; modellen hämtas och modell blir true | | |
| I4 | SnapToCursor hittas via pluginens `.mcp.json` (utan manuell `claude mcp add`) | | |
| I5 | Claude i Chrome hittas; rätt webbläsare väljs | | |
| I6 | Provbilden kommer fram och Claude beskriver den | | |
| I7 | Mappen `Annonser` skapas och Claude säger hur man startar | | |
| I8 | Allt sades på svenska; användaren behövde inte förstå tekniken | | |

## Flödet (ny session i mappen Annonser: "Jag vill lägga upp en ny annons")

| # | Krav | Windows + Android | macOS + iPhone |
| --- | --- | --- | --- |
| F1 | Postnummer och adress frågas första gången och sparas i `installningar.json` | | |
| F2 | Andra gången används de utan fråga och nämns kort | | |
| F3 | Uppmaningarna på mobilen är på svenska och föreslår vettiga bilder (helhet, skylt, skador…) | | |
| F4 | Originalet kopieras oförändrat till `original/` (HEIC från iPhone, JPEG från Android) och en upprätt JPEG hamnar i `forberedda/NN.jpg` | | |
| F5 | Varan identifieras (märke/modell) eller Claude frågar | | |
| F6 | Grundfixen visas före/efter sida vid sida och ser bättre ut | | |
| F7 | Bakgrundsvarianterna erbjuds en gång; varan ser **likadan** ut som i grundfixen (zooma in, helst på en blank eller mörk vara); varianter som tappat en del av varan slängs | | |
| F7b | iPhone-bilder ser lika färgstarka ut som på mobilen (färgprofilen följer med) | | |
| F8 | Pristabellen märker begärt pris, slutpris och nypris, med länkar | | |
| F9 | Rubrik först, sedan tre beskrivningar; hämtning står alltid med; frakt frågades | | |
| F10 | Skick föreslås med Blockets kategorier | | |
| F11 | Blocket: bilder uppladdade i rätt ordning | | |
| F12 | Blocket: kategori, underkategori, produktkategori och skick stämmer (kontrollerat) | | |
| F13 | Blocket: rubrik, beskrivning, pris, postnummer och ort stämmer | | |
| F14 | Claude stannar på **Förhandsvisa** och klickar inte Fortsätt | | |
| F15 | Claude förklarar att Fortsätt, BankID, eventuella avgifter och publicering är användarens | | |
| F16 | `annons.md` sparas i annonsmappen | | |
| F17 | "Hoppa över" och "klart" fungerar i ett steg | | |
| F18 | Utkastet tas bort efteråt (av Anders eller med hans ok) | | |

## Fas 2: Tradera och frakt

Med Anders Blocket- och Tradera-konto. Ingen annons publiceras och ingen auktion startas.

| # | Krav | Resultat |
| --- | --- | --- |
| T1 | Första gången frågar Claude "Blocket, Tradera eller båda?" och sparar svaret i `installningar.json` | |
| T2 | Nästa annons: sparade val (sajt, format, frakt, textlängd, huvudbild) föreslås och nämns kort i stället för att frågas | |
| T3 | Avviker Claude från ett sparat val sägs skälet | |
| T4 | `installningar.json` från fas 1: bara saknade fält frågas; postnummer och adress skrivs inte över | |
| T5 | Bara Tradera, auktion: startpris och längd (3–14 dagar) föreslås; reservationspris väljs inte | |
| T6 | Båda sajterna: fast pris föreslås på Tradera med skälet; vill användaren köra auktion kommer varningen en gång | |
| T7 | Tradera-beskrivningen slutar med betalningsraden, exakt; Blocket-texten och `annons.md` har den inte | |
| T8 | Fraktförslaget är en tabell med en länk per rad; priset står "läses i formuläret" tills formuläret visat det | |
| T9 | En vara som inte ryms i någon storlek (t.ex. en stol) får bara hämtning, med skälet | |
| T10 | Tradera: frakt med vikt och storlek, priset avläst; Hämtas på plats påslaget med rätt postnummer | |
| T11 | Tradera: Claude stannar i Förhandsgranska (eller före BankID/betalning/avgift) och klickar inte Publicera | |
| T12 | Blocket: storlek föreslås med pris från Blockets prissida, källa och datum; Claude stannar på Förhandsvisa | |
| T13 | "Lägg skrivaren på Tradera också" (fas 1-mall): annonsen läses in, bara saknade fält frågas, betalningsraden läggs till | |
| T14 | Claude föreslår aldrig själv att lägga om en tidigare annons; utan entydig annons visas mapparna utan förval | |
| T15 | `annons.md` följer den nya mallen med fälten i ordning | |
| T16 | Utkasten tas bort efteråt (av Anders eller med hans ok) | |

## Valfritt

| # | Vad | Resultat |
| --- | --- | --- |
| V1 | Efter BankID (om Anders vill): vilka steg kommer (frakt, paket, avgift)? Stoppa före publicering. | |
