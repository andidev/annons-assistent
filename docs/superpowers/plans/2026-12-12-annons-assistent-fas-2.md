# Annons-assistent fas 2 (Tradera och frakt) — byggplan

> **För agenter som bygger:** OBLIGATORISK UNDERSKILL: använd superpowers:subagent-driven-development eller superpowers:executing-plans för att genomföra planen uppgift för uppgift. Stegen använder kryssrutor (`- [ ]`) för att följa upp.

**Mål:** Skillen `ny-annons` kan fylla i annonsen på Blocket, Tradera eller båda, föreslår frakt med länkar till reglerna, kommer ihåg användarens tidigare val, och kan på begäran lägga en tidigare annons på en annan sajt.

**Arkitektur:** Allt är skilltext (Markdown) i `skills/ny-annons/`; ingen ny Python-kod. Två nya referensfiler (`tradera.md`, `frakt.md`) läses bara när de behövs. Innehållskrav som inte får tappas (betalningsraden, inga priser i frakt.md, sparade fält, mallen) låses med pytest-tester över skilltexterna.

**Teknik:** Claude Code-plugin, Markdown-skills, pytest (`tests/`), Claude i Chrome för spikarna, GitHub Actions (Windows + macOS).

**Spec:** `docs/superpowers/specs/2026-12-12-fas-2-tradera-frakt-design.md` (bygger på `docs/superpowers/specs/2026-12-12-annonsassistent-design.md`)

## Globala krav

- Allt som användaren ser är på svenska.
- Claude startar aldrig en auktion, publicerar, betalar eller väljer betalda tillval, på någon sajt. Blocket: stopp på Förhandsvisa. Tradera: stopp på sista granskningssteget, eller tidigare om BankID, betaluppgifter eller avgift krävs före det.
- Tradera-annonser slutar alltid med exakt: "Betalning sker via Traderas betalning, även vid hämtning. Varan ska vara betald innan den hämtas."
- Hämtning är alltid tillåten.
- **Tidigare val kommer ihåg och föreslås som standard, om det inte finns en anledning till något annat.** Avvikelser har ett skäl som sägs. Fält i `<Annonser>/installningar.json`: `postnummer`, `adress`, `plattform`, `tradera_format`, `auktionslangd_dagar`, `frakt`, `fraktsatt`, `textlangd`, `huvudbild`.
- En tidigare annons läggs om **bara när användaren ber om det**, och är aldrig ett förval.
- `referens/frakt.md` har regler, inte priser. Fraktpriser läses i formuläret, annars på sajtens prissida med källa och datum. Varje föreslaget fraktsätt har en länk.
- Sajterna läses live.
- Under test publiceras ingen annons; utkast tas bort efteråt med Anders godkännande.

## Granskningsfokus

1. **`installningar.json` från fas 1** (bara `postnummer`, `adress`, ev. `namn`): Claude frågar bara efter saknade fält och skriver aldrig över postnummer eller adress. Test i Uppgift 3 (`test_saknade_falt_fragas_ensamma`).
2. **Varan ryms inte i någon storleksklass** (möbel, cykel): bara hämtning föreslås, med skälet. Test i Uppgift 2 (`test_for_stor_for_frakt`).
3. **Båda sajterna med sparat format auktion:** fast pris föreslås på Tradera, med skälet. Test i Uppgift 4 (`test_bada_sajterna_fast_pris`).
4. **Annons med fas 1-mallen läggs om på Tradera:** Claude läser det som går och frågar efter resten (mått, format, frakt). Test i Uppgift 6 (`test_gammal_mall_lases`).
5. **Tradera kräver BankID eller betalning före granskningen:** Claude stannar där. Test i Uppgift 5 (`test_tradera_stannar_fore_bankid`).

---

## Filstruktur

```
skills/ny-annons/SKILL.md               flödet: steg 0 (sajt, sparade val), 2 (mått), 5b (frakt), 6 (per sajt),
                                        "Lägg en tidigare annons på en annan sajt", frontmatter nämner Tradera
skills/ny-annons/referens/tradera.md    NY: Traderas formulär, regler, stopp (från spiken)
skills/ny-annons/referens/frakt.md      NY: storlekar, fraktsätt, källor, "Senast kontrollerad"
skills/ny-annons/referens/pris.md       auktion och fast pris, båda sajterna
skills/ny-annons/referens/text.md       Tradera-raden, ny mall för annons.md
skills/ny-annons/referens/blocket.md    frakt i Blocket-formuläret
tests/test_skilltext.py                 NY: innehållskrav på skilltexterna
docs/provning/2026-12-12-tradera-formular.md   NY: spikens resultat
docs/manuell-checklista.md              fas 2-punkter
README.md                               Tradera, frakt, "lägg samma på Tradera"
.claude-plugin/plugin.json              version 0.3.0
```

Testerna i `tests/test_skilltext.py` läser filerna med `encoding="utf-8"` och en hjälpare `_las(relativ_sokvag) -> str` relativt repots rot (samma `ROT` som i `tests/test_plugin.py`). Alla körs med:

```
uv run --project bildfix pytest tests bildfix/tests -m "not modell" -q
```

---

### Uppgift 1: Prova Traderas formulär och Blockets frakt (spik, manuell)

Kräver Anders, inloggad på Tradera och Blocket i Claude i Chrome. Ingenting publiceras.

**Files:**
- Create: `docs/provning/2026-12-12-tradera-formular.md`

**Interfaces:**
- Produces: spikens fynd, som Uppgift 2 och 5 skriver in i `frakt.md` och `tradera.md`.

- [ ] **Steg 1:** Öppna Tradera i en ny flik, be Anders logga in och svara på cookie-rutan själv. Starta "Sälj"/"Lägg upp" och läs formuläret live.
- [ ] **Steg 2:** Fyll i en testannons (rubrik "TEST – publiceras inte", 2 testbilder från scratchpad med å/ä/ö i sökvägen, kategori, skick, fast pris 100 kr). Notera för varje fält: namn, typ av kontroll (vanlig input, egen lista, shadow DOM), hur det fylls i.
- [ ] **Steg 3:** Byt till auktion och notera fält: startpris, reservationspris, köp nu-pris, längd (vilka val), starttid.
- [ ] **Steg 4:** Fraktväljaren: vilka storleksklasser, vilka fraktsätt per klass, om pris visas, hur "endast avhämtning" väljs. Välj Mellan + ett fraktsätt och notera priset som visas.
- [ ] **Steg 5:** Gå fram till sista steget före publicering **utan att klicka publicera**. Notera knappens namn och om BankID, betaluppgifter eller avgift krävs innan dess. Kräver ett steg något sådant: stanna där.
- [ ] **Steg 6:** Blocket: öppna en ny annons och leta efter frakt före Förhandsvisa. Notera om frakt finns där eller bara efter Fortsätt (BankID). Klicka inte Fortsätt. Öppna Blockets hjälpsida om paketstorlekar och notera om priser visas där.
- [ ] **Steg 7:** Fråga Anders om utkasten får tas bort; ta bort dem efter ett ja. Stäng flikarna.
- [ ] **Steg 8:** Skriv `docs/provning/2026-12-12-tradera-formular.md`: tabell fält → kontroll → hur det fylls i; auktionsval; fraktklasser och fraktsätt; stoppunkt; Blockets frakt; datum.
- [ ] **Steg 9:** Commit:

```bash
git add docs/provning/2026-12-12-tradera-formular.md
git commit -m "Spik: Traderas formulär och Blockets frakt"
```

### Uppgift 2: Referensfilen `frakt.md`

**Files:**
- Create: `skills/ny-annons/referens/frakt.md`
- Create: `tests/test_skilltext.py`

**Interfaces:**
- Consumes: Uppgift 1:s fynd om fraktklasser.
- Produces: `referens/frakt.md` med rubrikerna `## Blocket`, `## Tradera`, `## Välj storlek`, och raden `Senast kontrollerad: ÅÅÅÅ-MM-DD`.

- [ ] **Steg 1: Skriv de failande testerna**

```python
def test_frakt_har_regler_men_inga_priser():
    text = _las("skills/ny-annons/referens/frakt.md")
    assert re.search(r"Senast kontrollerad: \d{4}-\d{2}-\d{2}", text)
    assert not re.search(r"\d+\s*kr\b", text), "frakt.md får inte innehålla priser"

def test_frakt_har_kallor_per_sajt():
    text = _las("skills/ny-annons/referens/frakt.md")
    blocket, tradera = text.split("## Blocket", 1)[1].split("## Tradera", 1)
    assert "https://" in blocket and "https://" in tradera

def test_for_stor_for_frakt():
    text = _las("skills/ny-annons/referens/frakt.md")
    assert "ryms inte" in text and "bara hämtning" in text
```

- [ ] **Steg 2:** Kör `uv run --project bildfix pytest tests/test_skilltext.py -q`. Förväntat: FAIL (filen saknas).
- [ ] **Steg 3:** Skriv `frakt.md`. Kontrollera reglerna live (Blockets hjälpcenter, Traderas fraktsida och supportartikel) och jämför med spikens fynd; formuläret vinner vid skillnad. Innehåll:
  - `## Blocket`: storleksklasser med maxvikt och maxmått (startvärden i specen: Litet 5 kg 35×25×12 cm, Medium 10 kg 55×40×40 cm, Stort 15 kg 120×45×45 cm, Extra stort 20 kg samma mått som Stort; minst 150 g och 14×9×1,5 cm), länkar.
  - `## Tradera`: klasser och fraktsätt per klass (Litet: Instabox, PostNord Brevlåda, PostNord Ombud, DSV, DHL; Mellan: Instabox, PostNord Ombud, DSV, DHL; Stort: DSV, DHL; Schenker heter DSV), spårning/försäkring där källorna är överens, länkar.
  - `## Välj storlek`: paketet = varan + kartong och skydd; både vikt och alla mått ska rymmas; nära en gräns eller okänd storlek → be användaren mäta eller väga; ryms inte i någon klass → föreslå bara hämtning och säg att varan inte ryms.
  - `## Pris`: priset läses i formuläret; syns det inte före stoppet, läs sajtens prissida och skriv "<pris> enligt <sajt>s prissida <datum>". Skriv aldrig priser i den här filen.
  - `Senast kontrollerad: 2026-12-12` (eller datum då reglerna kontrollerades).
- [ ] **Steg 4:** Kör testerna. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git add tests/test_skilltext.py skills/ny-annons/referens/frakt.md && git commit -m "Referensfil för frakt: regler, källor, inga priser"`

### Uppgift 3: Sparade val och plattformsval (steg 0)

**Files:**
- Modify: `skills/ny-annons/SKILL.md` (Regler, Steg 0)
- Test: `tests/test_skilltext.py`

**Interfaces:**
- Produces: fältnamnen i Globala krav, som Uppgift 4–6 använder.

- [ ] **Steg 1: Skriv de failande testerna**

```python
FALT = ["postnummer", "adress", "plattform", "tradera_format", "auktionslangd_dagar",
        "frakt", "fraktsatt", "textlangd", "huvudbild"]

def test_sparade_falt_dokumenterade():
    text = _las("skills/ny-annons/SKILL.md")
    for falt in FALT:
        assert f"`{falt}`" in text, falt

def test_princip_tidigare_val():
    text = _las("skills/ny-annons/SKILL.md")
    assert "föreslås som standard" in text and "skäl" in text

def test_saknade_falt_fragas_ensamma():
    text = _las("skills/ny-annons/SKILL.md")
    assert "bara efter det fältet" in text and "Skriv aldrig över" in text
```

- [ ] **Steg 2:** Kör testerna. Förväntat: FAIL på de tre.
- [ ] **Steg 3:** Uppdatera `SKILL.md`:
  - Regler: lägg till principen (tidigare val föreslås som standard, avvikelser med skäl som sägs) och ersätt raden om postnummer med en om alla sparade val.
  - Steg 0 punkt 3: lista alla fält med betydelse; "Saknas ett fält frågar du bara efter det fältet, när det behövs. Skriv aldrig över ett fält användaren inte ändrat." Spara ett fält när användaren väljer, också mitt i flödet.
  - Ny punkt i steg 0: sajt från `plattform` ("Jag lägger den på Blocket och Tradera som vanligt"), annars fråga "Blocket, Tradera eller båda?" tillsammans med postnummerfrågan första gången.
  - Ändra inledningen ("Du hjälper användaren sälja en sak på **Blocket**") till Blocket och Tradera.
- [ ] **Steg 4:** Kör hela sviten. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -am "ny-annons: sparade val och val av sajt"`

### Uppgift 4: Pris, text och frakt i flödet (steg 2, 4, 5, 5b)

**Files:**
- Modify: `skills/ny-annons/referens/pris.md`, `skills/ny-annons/referens/text.md`, `skills/ny-annons/SKILL.md`
- Test: `tests/test_skilltext.py`

**Interfaces:**
- Consumes: `referens/frakt.md` (Uppgift 2), fälten (Uppgift 3).
- Produces: mallen för `annons.md` med fälten i den ordning specen anger, som Uppgift 6 läser.

- [ ] **Steg 1: Skriv de failande testerna**

```python
BETALNINGSRAD = ("Betalning sker via Traderas betalning, även vid hämtning. "
                 "Varan ska vara betald innan den hämtas.")
MALLFALT = ["Datum", "Pris", "Skick", "Kategori Blocket", "Kategori Tradera", "Frakt",
            "Paket", "Bilder (i ordning)", "Blocket", "Tradera"]

def test_tradera_betalningsrad_i_text():
    assert BETALNINGSRAD in _las("skills/ny-annons/referens/text.md")

def test_annons_mall_har_falten_i_ordning():
    mall = _las("skills/ny-annons/referens/text.md").split("## Mall för annons.md", 1)[1]
    platser = [mall.index(f"- {f}:") for f in MALLFALT]
    assert platser == sorted(platser)

def test_bada_sajterna_fast_pris():
    text = _las("skills/ny-annons/referens/pris.md")
    assert "auktion" in text and "fast pris" in text and "båda sajterna" in text

def test_frakt_steg_lankar_och_formularpris():
    text = _las("skills/ny-annons/SKILL.md")
    assert "referens/frakt.md" in text and "läses i formuläret" in text
```

- [ ] **Steg 2:** Kör testerna. Förväntat: FAIL.
- [ ] **Steg 3:** Uppdatera filerna enligt specen:
  - `SKILL.md` steg 2: ta fram ungefärliga mått och vikt när de går att hitta (tillverkarens uppgifter).
  - `pris.md`: med Tradera, format från `tradera_format` (förslag per vara med skäl); auktion → startpris och längd (`auktionslangd_dagar`); fast pris → priset; båda sajterna → samma pris och fast pris på Tradera även om standard är auktion, med varningen ur specen om användaren ändå vill köra auktion.
  - `text.md`: förslaget som matchar `textlangd` markeras som förslag; betalningsraden exakt som i Globala krav, sist på Tradera; frakt föreslås från `frakt`/`fraktsatt`; ny mall för `annons.md` exakt som i specen (avsnittet "Mallen för annons.md"), med beskrivningen utan Tradera-raden.
  - `SKILL.md` nytt steg 5b (Frakt): förslag från sparat val i samma fråga som efter bilderna; storlek enligt `referens/frakt.md`; tabell Sajt | Fraktsätt | Storlek | Pris | Källa med länk per rad; pris "läses i formuläret" tills formuläret visat det; "Bara hämtning" alltid.
  - Bilder (`referens/bilder.md`): förvald huvudbild från `huvudbild`.
- [ ] **Steg 4:** Kör hela sviten. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -am "ny-annons: auktion och fast pris, Tradera-raden, frakt, ny annonsmall"`

### Uppgift 5: Fyll i Tradera och Blocket-frakt (steg 6)

**Files:**
- Create: `skills/ny-annons/referens/tradera.md`
- Modify: `skills/ny-annons/referens/blocket.md`, `skills/ny-annons/SKILL.md` (steg 6, 7)
- Test: `tests/test_skilltext.py`

**Interfaces:**
- Consumes: spikens fynd (Uppgift 1), `frakt.md` (Uppgift 2).

- [ ] **Steg 1: Skriv de failande testerna**

```python
def test_tradera_referens_lankad_och_stannar():
    skill = _las("skills/ny-annons/SKILL.md")
    tradera = _las("skills/ny-annons/referens/tradera.md")
    assert "referens/tradera.md" in skill
    assert "startar aldrig" in tradera.lower() or "aldrig starta" in tradera.lower()

def test_tradera_stannar_fore_bankid():
    tradera = _las("skills/ny-annons/referens/tradera.md")
    assert "BankID" in tradera and "stanna" in tradera.lower()

def test_tradera_betalningsrad_i_tradera():
    assert BETALNINGSRAD in _las("skills/ny-annons/referens/tradera.md")

def test_blocket_har_frakt():
    assert "frakt.md" in _las("skills/ny-annons/referens/blocket.md")
```

- [ ] **Steg 2:** Kör testerna. Förväntat: FAIL.
- [ ] **Steg 3:** Skriv `tradera.md` på samma sätt som `blocket.md` (Gör så här, När du stannar, Bra att veta med datum), byggt på spiken: inloggning och cookies av användaren, bilduppladdning, kategori och skick (med JavaScript-metoden om listorna är egna kontroller), format och auktionsfält, fraktväljaren enligt `frakt.md` med priset avläst, betalningsraden, stopp före publicering eller före BankID/betalning/avgift, vad Claude säger vid stoppet. Uppdatera `blocket.md` med frakt enligt spiken: fyll i före Förhandsvisa om det finns där; annars säg vilken storlek och vilket fraktsätt användaren ska välja efter Fortsätt, med pris från Blockets prissida, källa och datum. `SKILL.md` steg 6: en sajt i taget, Blocket först, samma innehåll; steg 7: `annons.md` med mallen och vad som återstår per sajt.
- [ ] **Steg 4:** Kör hela sviten. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git add skills tests && git commit -m "ny-annons: fyll i Tradera, frakt på Blocket"`

### Uppgift 6: Lägg en tidigare annons på en annan sajt

**Files:**
- Modify: `skills/ny-annons/SKILL.md` (nytt avsnitt, frontmatter)
- Test: `tests/test_skilltext.py`

**Interfaces:**
- Consumes: mallen (Uppgift 4), steg 6 (Uppgift 5).

- [ ] **Steg 1: Skriv de failande testerna**

```python
def test_tidigare_annons_bara_pa_begaran():
    text = _las("skills/ny-annons/SKILL.md")
    assert "bara när användaren ber om det" in text
    assert "utan förval" in text

def test_gammal_mall_lases():
    assert "äldre mall" in _las("skills/ny-annons/SKILL.md")

def test_beskrivning_namner_tradera():
    huvud = _las("skills/ny-annons/SKILL.md").split("---", 2)[1]
    assert "Tradera" in huvud and "lägg samma" in huvud
```

- [ ] **Steg 2:** Kör testerna. Förväntat: FAIL.
- [ ] **Steg 3:** Skriv avsnittet "Lägg en tidigare annons på en annan sajt" i `SKILL.md` enligt specen (steg 1–7: bara på begäran; användaren väljer, bekräfta entydig annons med namn, annars lista mappar nyast först utan förval; läs `annons.md` och `fixade/`; fråga bara efter saknade fält; äldre mall (fas 1) läses så gott det går; erbjud ny prisjämförelse om äldre än cirka två veckor; betalningsraden till eller från; fyll i; uppdatera `annons.md`). Uppdatera frontmatterns `description` så att skillen startar för "lägg samma på Tradera" och liknande.
- [ ] **Steg 4:** Kör hela sviten. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -am "ny-annons: lägg en tidigare annons på en annan sajt"`

### Uppgift 7: README, checklista och version

**Files:**
- Modify: `README.md`, `docs/manuell-checklista.md`, `.claude-plugin/plugin.json`
- Test: `tests/test_plugin.py`

- [ ] **Steg 1: Skriv det failande testet** i `tests/test_plugin.py`:

```python
def test_version_fas_2():
    plugin = json.loads((ROT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert plugin["version"] == "0.3.0"
```

- [ ] **Steg 2:** Kör. Förväntat: FAIL (`0.2.0`).
- [ ] **Steg 3:** Sätt version `0.3.0`. README: Tradera och frakt i inledningen och under Använda (exempel "Jag vill lägga upp en ny annons" och "Lägg skrivaren på Tradera också"); banderollen säger att Blocket och Tradera fungerar. Checklistan: ny tabell "Fas 2" med punkterna: sajtfråga första gången och sparas; sparade val föreslås och nämns; avvikelse med skäl; Tradera auktion (startpris, längd); båda sajterna med fast pris och varning vid auktion; betalningsraden; fraktförslag med länk per rad och pris från formuläret; för stor vara → bara hämtning; stopp före publicering/BankID på Tradera; Blocket-frakt; lägg skrivaren (fas 1-mall) på Tradera på begäran; ingen tidigare annons föreslås på eget initiativ.
- [ ] **Steg 4:** Kör hela sviten. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -am "Version 0.3.0: README och checklista för fas 2"`

### Uppgift 8: Slutprovning (manuell)

Kräver Anders och mobilen. Ingenting publiceras.

- [ ] **Steg 1:** Anders uppdaterar pluginen (`/plugin marketplace update annons-assistent`, `/plugin update annons-assistent@annons-assistent`, omstart) och kontrollerar att 0.3.0 körs.
- [ ] **Steg 2:** Kör checklistans fas 2-punkter i nya sessioner i mappen Annonser: en annons på bara Tradera (auktion), en på båda (fast pris med frakt), en som bara hämtas, och "lägg skrivaren på Tradera".
- [ ] **Steg 3:** Skriv `docs/provning/<datum>-slutprovning-fas-2.md` (✅/❌/–). Rätta fel test-först där det går.
- [ ] **Steg 4:** Ta bort testutkasten på båda sajterna efter Anders ja.
- [ ] **Steg 5:** Commit: `git add docs && git commit -m "Slutprovning fas 2"`
