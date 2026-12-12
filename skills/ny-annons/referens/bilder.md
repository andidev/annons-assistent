# Bilder och bildfix

Alla `bildfix`-kommandon nedan körs som `uv run --project "<pluginens rot>/bildfix" bildfix …`
(se SKILL.md, Sökvägar). `<annonsmapp>` är mappen som skapades i Steg 0.

## Ta bilderna

Be om en bild i taget med `request_photo` och en kort svensk uppmaning, som syns på mobilen.
**Spara varje bild direkt** (se Spara nedan) och titta sedan på den sparade JPEG-filen. En
iPhone-bild (HEIC) kan du annars inte alltid se.

1. **Helhet:** "Ta en bild på hela varan, rakt framifrån, med lugn bakgrund."
2. Titta på bilden och föreslå nästa bild utifrån varan, ungefär i den här ordningen:
   - **typskylt eller etikett** (märke, modell, serienummer),
   - **skador eller slitage** som köparen bör se,
   - **baksida eller sidor**,
   - **tillbehör** som ingår.
3. Normalt behövs 2–5 bilder. Säg när du tror att det räcker ("Jag tror det här räcker. Vill du
   ta någon mer?").

Är en bild oanvändbar (suddig, för mörk, varan syns inte), säg det och be om en ny. Skickar
användaren en video eller fil i stället för en bild, använd den om det går.

### Spara

1. **Kopiera originalfilen oförändrad** från SnapToCursor till `<annonsmapp>/original/`, med
   numret och originalets filändelse, t.ex. `original/01.heic` eller `original/01.jpg`.
   SnapToCursor kan rensa gamla bilder, så annonsmappen ska ha sin egen kopia.
2. Gör en upprätt JPEG att arbeta med:

   ```
   bildfix forbered "<annonsmapp>/original/01.heic" "<annonsmapp>/forberedda/01.jpg"
   ```

Numrera i den ordning bilderna togs: `01`, `02` och så vidare.

## Bildfix

Gör grundfixen för varje bild. Titta på bilden och bestäm värdena själv:

```
bildfix fixa "<annonsmapp>/forberedda/01.jpg" "<annonsmapp>/fixade/01.jpg" --vrid 2.5 --beskar 0.05,0.10,0.95,0.92 --ljus 1.15 --kontrast 1.05 --varme 0.1
```

- `--vrid`: grader **moturs**. Räta upp så att lodräta och vågräta linjer blir raka (golv,
  bordskant, varans kanter). Högst ±45. Vridningen beskär själv bort hörnen.
- `--beskar`: vänster,topp,höger,botten som andelar 0–1 av bilden du tittade på (`forberedda`). Vridningen tar
  sedan bort lite till i kanterna, så beskär inte tätt inpå varan. Ta bort
  onödig omgivning men låt varan få lite luft.
- `--ljus` och `--kontrast`: 1.0 är oförändrat. Var försiktig, ungefär 0.8–1.4.
- `--varme`: -1 till 1. Positivt betyder varmare (mot gult inomhusljus). Rätta bara tydliga
  färgstick.
- Utelämna det som inte behövs. Titta på resultatet och justera en gång om det blev fel.

**Visa före och efter** sida vid sida:

```
bildfix jamfor "<annonsmapp>/jamfor-01.jpg" "<annonsmapp>/forberedda/01.jpg" "<annonsmapp>/fixade/01.jpg" --etiketter "Före,Efter"
```

Visa jämförelsebilden för användaren. Skicka den med SendUserFile om det verktyget finns,
annars öppna den i standardvisaren och be användaren titta. Fråga: "Ser det bra ut?" Användaren
kan också säga "samma för alla", och då gör du grundfixen för resten och visar alla på en gång.

### Proffsvarianter (erbjud en gång per annons)

Fråga en gång: "Vill du prova suddig eller vit bakgrund för att bilderna ska se proffsigare ut?
Själva varan ändras inte." Säger användaren ja, gör båda för huvudbilden:

```
bildfix bakgrund "<annonsmapp>/fixade/01.jpg" "<annonsmapp>/fixade/01-suddig.jpg" --stil suddig
bildfix bakgrund "<annonsmapp>/fixade/01.jpg" "<annonsmapp>/fixade/01-vit.jpg" --stil vit
```

**Titta noga på varianterna innan du visar dem.** Modellen som hittar varan kan missa delar
(sladdar, tunna ben, glas, blanka eller mörka partier). Är någon del av varan suddig, vit eller
bortklippt, släng den varianten och säg kort varför. Annonsen får aldrig visa en vara som
saknar en del. Visa sedan de godkända varianterna med `jamfor` och etiketterna
`Grundfix,Suddig bakgrund,Vit bakgrund` (bara de som är kvar). Låt användaren välja, och använd samma stil för de andra bilderna om hen vill. Säger kommandot att det inte
hittade någon vara eller att varan fyller hela bilden, säg det kort och behåll grundfixen.

**Bildordning:** första bilden blir huvudbild på Blocket. Föreslå helhetsbilden först och
fråga om ordningen är bra.
