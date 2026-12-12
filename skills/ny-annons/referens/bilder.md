# Bilder och bildfix

Alla `bildfix`-kommandon nedan körs som `uv run --project "<pluginens rot>/bildfix" bildfix …`
(se SKILL.md, Sökvägar). `<annonsmapp>` är mappen som skapades i Steg 0.

## Ta bilderna

Be om en bild i taget med `request_photo` och en kort svensk uppmaning, som syns på mobilen.
**Spara varje bild direkt** (se Spara nedan) och titta sedan på den sparade JPEG-filen. En
iPhone-bild (HEIC) kan du annars inte alltid se.

1. **Helhet:** "Ta en bild på hela varan, rakt framifrån, med lugn bakgrund. Inga händer i bilden."
2. Titta på bilden och föreslå nästa bild utifrån varan, ungefär i den här ordningen:
   - **typskylt eller etikett** (märke, modell, serienummer),
   - **skador eller slitage** som köparen bör se,
   - **baksida eller sidor**,
   - **tillbehör** som ingår.
   Varje uppmaning slutar med "Inga händer i bilden." när varan kan stå eller ligga själv
   (vänd den upp och ner på bordet i stället för att hålla den).
3. Normalt behövs 2–5 bilder. Säg när du tror att det räcker ("Jag tror det här räcker. Vill du
   ta någon mer?").

### Granska varje bild direkt

När bilden är sparad och du har tittat på den, kontrollera innan du ber om nästa:

- **Står den rätt?** Text, etiketter och varan ska vara rättvända. Är bilden upp och ner eller
  på sidan: notera `--rotera` för grundfixen (se Bildfix). Den går att rätta, be inte om en ny.
- **Täcker något varan?** Händer, fingrar eller annat som ligger **över** varan går inte att
  ta bort i efterhand (då skulle delar av varan behöva hittas på). Be om en ny bild direkt:
  "Fingrarna täcker skrivarens kant. Ställ den på bordet och ta om bilden utan händer."
- **Går den att använda?** Är den suddig, för mörk eller syns inte varan, be om en ny.

Skickar användaren en video eller fil i stället för en bild, använd den om det går.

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

- `--rotera`: 90, 180 eller 270 grader **moturs**, för bilder som är upp och ner (180) eller på
  sidan. Görs först, förlustfritt. `--beskar` gäller bilden **efter** `--rotera`.
- `--vrid`: grader **moturs**. Räta upp så att lodräta och vågräta linjer blir raka (golv,
  bordskant, varans kanter). Högst ±45. Vridningen beskär själv bort hörnen.
- `--beskar`: vänster,topp,höger,botten som andelar 0–1 av bilden du tittade på (`forberedda`,
  vänd enligt `--rotera`). Vridningen tar sedan bort lite till i kanterna, så beskär inte tätt
  inpå varan. Ta bort onödig omgivning men låt varan få lite luft.
- `--ljus` och `--kontrast`: 1.0 är oförändrat. Var försiktig, ungefär 0.8–1.4.
- `--varme`: -1 till 1. Positivt betyder varmare (mot gult inomhusljus). Rätta bara tydliga
  färgstick.
- Utelämna det som inte behövs.

**Kontrollera resultatet själv innan du visar det.** Titta på varje fixad bild: står den rätt,
är varan (eller detaljen, till exempel etiketten) centrerad med lite luft runt, och är inget
viktigt bortbeskuret? Rätta och gör om innan användaren ser den.

**Visa före och efter** sida vid sida:

```
bildfix jamfor "<annonsmapp>/jamfor-01.jpg" "<annonsmapp>/forberedda/01.jpg" "<annonsmapp>/fixade/01.jpg" --etiketter "Före,Efter"
```

Visa jämförelsebilden för användaren. Skicka den med SendUserFile om det verktyget finns,
annars öppna den i standardvisaren och be användaren titta. Fråga: "Ser det bra ut?" Användaren
kan också säga "samma för alla", och då gör du grundfixen för resten och visar alla på en gång.

### Proffsvarianter (gör dem direkt för huvudbilden)

Fråga inte först: gör suddig och vit bakgrund för huvudbilden samtidigt som grundfixen.

```
bildfix bakgrund "<annonsmapp>/fixade/01.jpg" "<annonsmapp>/fixade/01-suddig.jpg" --stil suddig
bildfix bakgrund "<annonsmapp>/fixade/01.jpg" "<annonsmapp>/fixade/01-vit.jpg" --stil vit
```

**Titta noga på varianterna innan du visar dem.** Modellen som hittar varan kan missa delar
(sladdar, tunna ben, glas, blanka eller mörka partier). Är någon del av varan suddig, vit eller
bortklippt, släng den varianten och säg kort varför. Annonsen får aldrig visa en vara som
saknar en del. Säger kommandot att det inte hittade någon vara eller att varan fyller hela
bilden, hoppa över varianterna och säg det kort.

Visa huvudbilden i **en** jämförelse med etiketterna `Före,Grundfix,Suddig bakgrund,Vit bakgrund`
(bara de som är kvar), och de andra bildernas före och efter i samma meddelande. Markera varianten från
`huvudbild` som förvald. Låt användaren välja huvudbild, spara valet i `huvudbild` och använd samma
stil för de andra bilderna om hen vill.

**Bildordning:** första bilden blir huvudbild på Blocket och Tradera. Föreslå helhetsbilden först och
fråga om ordningen är bra.
