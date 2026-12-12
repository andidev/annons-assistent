# Annons-assistent fas 1 (Blocket) — byggplan

> **För agenter som bygger:** OBLIGATORISK UNDERSKILL: använd superpowers:subagent-driven-development eller superpowers:executing-plans för att genomföra planen uppgift för uppgift. Stegen använder kryssrutor (`- [ ]`) för att följa upp.

**Mål:** En Claude Code-plugin som på svenska tar användaren från "ny annons" till en ifylld Blocket-annons som står på granska-steget, med bilder från mobilen som har fixats av lokala skript.

**Arkitektur:** Pluginen har två skills (`ny-annons` för flödet, `installera` för installation och kontroll) som instruerar Claude. Ett litet Python-paket, `bildfix`, gör all bildbehandling på kommando: Claude bestämmer parametrarna genom att titta på bilden och skriptet utför dem exakt. SnapToCursor (MCP, följer med pluginen via `.mcp.json`) tar bilderna, och Claude i Chrome fyller i Blocket genom att läsa sidan live.

**Teknik:** Claude Code-plugin (`.claude-plugin/plugin.json`, `marketplace.json`, skills, `.mcp.json`); Python ≥3.11 <3.14 via uv; Pillow, pillow-heif, rembg (onnxruntime, modellen `isnet-general-use`); pytest; GitHub Actions (Windows + macOS).

**Spec:** `docs/superpowers/specs/2026-12-12-annonsassistent-design.md`

## Globala krav

- Allt som användaren ser är på svenska: skilltexter, mobiluppmaningar, felmeddelanden från `bildfix`, README.
- Fungerar fullt ut på Windows och macOS.
- Bilder kan komma som HEIC, JPEG eller PNG, från både iPhone och Android.
- Bildförbättring rör aldrig varans pixlar: bara geometri, globalt ljus/kontrast/värme och bakgrund runt objektet. Varans pixlar kommer från originalfotot.
- Claude publicerar aldrig, betalar aldrig och väljer aldrig betalda tillval. Claude stannar på Blockets Förhandsvisa; Fortsätt, BankID, paket/avgifter och publicering gör användaren. Syns en avgift: säg vad det kostar.
- Postnummer och adress sparas en gång i `~/Annonser/installningar.json` och återanvänds alltid (se spec, Filer).
- Hämtning på plats är alltid tillåten. Frakt frågas per vara.
- Prisjämförelser märks alltid som *begärt pris*, *slutpris* eller *nypris*.
- Sajterna läses live; inga fasta skript för var fälten ligger.
- Mapp per annons: `~/Annonser/<ÅÅÅÅ-MM-DD> <vara>/` med `original/`, `fixade/` och `annons.md`.
- Under test publiceras ingen annons. Ett utkast som sajten sparat tas bort efteråt.

## Granskningsfokus

1. **iPhone-bilder med EXIF-rotation** (porträttbild som lagras liggande): `forbered` ska ge en upprätt JPEG. Test i Uppgift 2.
2. **Mycket stora bilder** (48 MP): `forbered` skalar ner så att längsta sidan är 2560 px och behåller proportionerna. Test i Uppgift 2.
3. **Sökvägar med å/ä/ö och mellanslag** (`Annonser/2026-12-12 Gräsklippare Husqvarna/`), särskilt på Windows: alla kommandon fungerar. Test i Uppgift 2 och 6 (CLI).
4. **Svarta hörn efter uppräktning:** `fixa --vrid` beskär till den största raka rektangeln inuti, så att det inte blir några fyllda hörn. Test i Uppgift 3.
5. **Masken misslyckas** (tom, eller täcker hela bilden): `bakgrund` vägrar med ett svenskt fel i stället för att lämna en vit eller suddig bild utan vara. Test i Uppgift 4.

---

## Filstruktur

```
.claude-plugin/plugin.json          pluginens manifest
.claude-plugin/marketplace.json     gör repot installerbart som marketplace
.mcp.json                           SnapToCursor som MCP-server
skills/ny-annons/SKILL.md           huvudflödet (steg 0–7)
skills/ny-annons/referens/bilder.md bildsteget: vilka bilder, bildfix, visa före/efter
skills/ny-annons/referens/pris.md   prissökning och tabell
skills/ny-annons/referens/text.md   rubrik, beskrivning, skick, mall för annons.md
skills/ny-annons/referens/blocket.md ifyllning på Blocket och stoppregler
skills/installera/SKILL.md          installation och kontroll
bildfix/pyproject.toml              Python-paketet, entrypoint `bildfix`
bildfix/src/bildfix/forbered.py     HEIC/PNG/JPEG → upprätt JPEG
bildfix/src/bildfix/fixa.py         vrid, beskär, ljus, kontrast, värme
bildfix/src/bildfix/bakgrund.py     mask + suddig/vit bakgrund
bildfix/src/bildfix/jamfor.py       bilder sida vid sida
bildfix/src/bildfix/kontroll.py     miljökontroll
bildfix/src/bildfix/cli.py          kommandon
bildfix/tests/…                     pytest
tests/test_plugin.py                strukturtest för pluginen
.github/workflows/test.yml          CI på windows-latest och macos-latest
docs/provning/…                     resultat från manuella provningar
docs/manuell-checklista.md          slutprovning
LICENSE                             Apache-2.0, samma som snap-to-cursor
```

Strukturtestet körs från repots rot med `uv run --project bildfix pytest tests bildfix/tests`.

---

### Uppgift 1: Prova bilduppladdning till Blocket (spik, manuell)

Görs först eftersom resten av steg 6 bygger på den (spec: "Bilduppladdningen via Claude i Chrome provas först av allt i fas 1").

**Filer:**
- Skapa: `docs/provning/2026-12-xx-blocket-uppladdning.md`

- [ ] **Steg 1:** Med Anders närvarande och inloggad på Blocket i Chrome: öppna "lägg in annons" via Claude i Chrome, välj en kategori, fyll i rubrik, och ladda upp två lokala JPEG-filer (en sökväg med å/ä/ö och mellanslag) med Claude i Chromes filuppladdning.
- [ ] **Steg 2:** Gå fram till granska-steget utan att publicera. Notera: om BankID eller annan verifiering dyker upp, var avgift visas, vad granska-steget heter, om ett utkast sparas och hur det tas bort.
- [ ] **Steg 3:** Avbryt och ta bort eventuellt utkast.
- [ ] **Steg 4:** Skriv resultatet i provningsfilen: fungerade uppladdningen (ja/nej/delvis), vad som behövdes, och svaren från steg 2. Fungerar den inte: Uppgift 8 använder reservplanen (Claude säger vilka filer och i vilken ordning han ska dra in).
- [ ] **Steg 5:** Commit: `git add docs/provning && git commit -m "Provning: bilduppladdning till Blocket"`

### Uppgift 2: Pluginens skelett och `bildfix forbered`

**Filer:**
- Skapa: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.mcp.json`, `LICENSE`, `bildfix/pyproject.toml`, `bildfix/src/bildfix/__init__.py`, `bildfix/src/bildfix/forbered.py`, `bildfix/tests/conftest.py`, `bildfix/tests/test_forbered.py`, `tests/test_plugin.py`, `.github/workflows/test.yml`

**Gränssnitt:**
- Skapar: `forbered(src: Path, dst: Path, max_sida: int = 2560) -> Path` (skriver JPEG med kvalitet 90, returnerar `dst`).
- Skapar: fixturen `bild(tmp_path, namn="test.jpg", storlek=(400, 300), farg=(200, 100, 50)) -> Path` i `conftest.py`, som används av alla bildtester.

Manifest: `plugin.json` har `name: "annons-assistent"` och en svensk `description`. `marketplace.json` heter `annons-assistent` och listar pluginen med `source: "./"`. `.mcp.json` lägger till `snaptocursor` som http-server på `http://127.0.0.1:47801/mcp`. pyproject: paketet `bildfix`, `requires-python = ">=3.11,<3.14"`, beroendena `pillow>=10`, `pillow-heif>=0.16`, `rembg>=2.0.60`, `onnxruntime`, dev-beroende `pytest`, och skriptet `bildfix = "bildfix.cli:main"`.

- [ ] **Steg 1: Skriv de felande testerna**

```python
# bildfix/tests/test_forbered.py
def test_heic_blir_jpeg(tmp_path):          # skapa HEIC med pillow_heif, forbered → JPEG
    ut = forbered(heic_fil, tmp_path / "ut.jpg")
    assert Image.open(ut).format == "JPEG"

def test_exif_rotation_rattas(tmp_path):    # 400x300 med EXIF Orientation=6
    assert Image.open(forbered(src, tmp_path / "ut.jpg")).size == (300, 400)

def test_stor_bild_skalas_ner(tmp_path):    # 8000x6000
    assert Image.open(forbered(src, tmp_path / "ut.jpg")).size == (2560, 1920)

def test_liten_bild_skalas_inte_upp(tmp_path):  # 400x300 → 400x300

def test_svensk_sokvag_med_mellanslag(tmp_path):
    mapp = tmp_path / "2026-12-12 Gräsklippare Husqvarna" / "original"
    assert forbered(bild(mapp.parent, "å ä ö.png"), mapp / "01.jpg").exists()   # skapar mappen
```

```python
# tests/test_plugin.py
def test_manifest_ar_giltig_json():   # plugin.json, marketplace.json, .mcp.json laddas; name == "annons-assistent"
def test_skill_lankar_finns():         # varje referens/*.md som nämns i skills/*/SKILL.md finns
def test_skills_har_frontmatter():     # varje SKILL.md börjar med --- och har name och description
```

- [ ] **Steg 2:** Kör `uv run --project bildfix pytest tests bildfix/tests -v`. Förväntat: FAIL (modulen finns inte).
- [ ] **Steg 3:** Skriv manifesten, pyproject, LICENSE (Apache-2.0) och `forbered`. `forbered` registrerar HEIF-öppnaren, kör `ImageOps.exif_transpose`, konverterar till RGB, gör `thumbnail((max_sida, max_sida))` och skapar `dst.parent`. `test_skill_lankar_finns` passerar trivialt tills skills finns.
- [ ] **Steg 4:** Skriv `.github/workflows/test.yml`: matrisen `windows-latest` och `macos-latest`, `astral-sh/setup-uv`, kör `uv run --project bildfix pytest tests bildfix/tests -m "not modell"`.
- [ ] **Steg 5:** Kör testerna. Förväntat: PASS.
- [ ] **Steg 6:** Commit: `git commit -m "Pluginskelett och bildfix forbered"` med filerna ovan.

### Uppgift 3: `bildfix fixa`

**Filer:**
- Skapa: `bildfix/src/bildfix/fixa.py`, `bildfix/tests/test_fixa.py`

**Gränssnitt:**
- Konsumerar: fixturen `bild`.
- Skapar: `fixa(src: Path, dst: Path, vrid: float = 0.0, beskar: tuple[float, float, float, float] | None = None, ljus: float = 1.0, kontrast: float = 1.0, varme: float = 0.0) -> Path`. `vrid` i grader moturs. `beskar` = (vänster, topp, höger, botten) som andelar 0–1 av bilden *efter* vridningen. `ljus` och `kontrast` är faktorer (1.0 = oförändrat). `varme` är −1.0 till 1.0 (positivt = varmare). Ogiltiga värden ger `ValueError` med ett svenskt meddelande.

- [ ] **Steg 1: Skriv de felande testerna**

```python
def test_inga_parametrar_ger_samma_bild(tmp_path):     # pixelskillnad max 2 (JPEG)
def test_vridning_ger_inga_svarta_horn(tmp_path):     # vit 400x300, vrid=5 → alla fyra hörnpixlarna > 240
def test_vridning_beskar_till_inre_rektangel(tmp_path):  # vrid=5 → bredd < 400 och höjd < 300
def test_beskar_andelar(tmp_path):                     # 400x300, beskar=(0.25,0,0.75,1) → (200, 300)
def test_ljus_hojer_medelvarde(tmp_path):              # ljus=1.3 → medelljus högre än originalets
def test_varme_okar_rott_minskar_blatt(tmp_path):      # varme=0.5 → R-medel upp, B-medel ner
def test_ogiltig_beskarning_ger_fel(tmp_path):         # beskar=(0.8,0,0.2,1) → ValueError
```

- [ ] **Steg 2:** Kör `uv run --project bildfix pytest bildfix/tests/test_fixa.py -v`. Förväntat: FAIL.
- [ ] **Steg 3:** Implementera i ordningen vrid → beskär till den inre rektangeln → `beskar` → ljus → kontrast → värme. Den största raka rektangeln inuti en bild (b × h) som vridits vinkeln a:

```python
def inre_rektangel(b, h, a_rad):
    sin_a, cos_a = abs(math.sin(a_rad)), abs(math.cos(a_rad))
    lang, kort = max(b, h), min(b, h)
    if kort <= 2 * sin_a * cos_a * lang or abs(sin_a - cos_a) < 1e-10:
        x = 0.5 * kort
        wr, hr = (x / sin_a, x / cos_a) if b >= h else (x / cos_a, x / sin_a)
    else:
        cos_2a = cos_a * cos_a - sin_a * sin_a
        wr, hr = (b * cos_a - h * sin_a) / cos_2a, (h * cos_a - b * sin_a) / cos_2a
    return wr, hr
```

  Använd `Image.rotate(vrid, resample=BICUBIC, expand=True)` och beskär centrerat till `inre_rektangel`. Värme: multiplicera R med `1 + 0.1*varme` och B med `1 - 0.1*varme`.
- [ ] **Steg 4:** Kör testerna. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -m "bildfix fixa"`

### Uppgift 4: `bildfix bakgrund`

**Filer:**
- Skapa: `bildfix/src/bildfix/bakgrund.py`, `bildfix/tests/test_bakgrund.py`

**Gränssnitt:**
- Skapar: `Segmenterare = Callable[[Image.Image], Image.Image]` (returnerar en L-mask, 255 = vara).
- Skapar: `rembg_segmenterare(modell: str = "isnet-general-use") -> Segmenterare`
- Skapar: `byt_bakgrund(src: Path, dst: Path, stil: Literal["suddig", "vit"], segmenterare: Segmenterare, styrka: float = 12.0) -> Path`. `styrka` är oskärperadien för `suddig`.
- Skapar: `class MaskFel(Exception)` med ett svenskt meddelande, när masken täcker under 2 % eller över 98 % av bilden.
- Skapar: `hamta_modell(modell: str = "isnet-general-use") -> None` (laddar ner modellen till rembgs cache).

Komposition: `Image.composite(original, ny_bakgrund, mask)`, där masken bara mjukas upp i kanten (GaussianBlur radie 2 och sedan `max(mask, originalmask)`), så att inre varupixlar är exakt originalets.

- [ ] **Steg 1: Skriv de felande testerna** (med en falsk segmenterare som ger en rektangel i mitten, så att modellen inte behövs)

```python
def test_varans_pixlar_ar_oforandrade(tmp_path):   # brusbild, rektangelmask; ut sparas som PNG
    # varje pixel minst 4 px innanför maskens kant == originalets
def test_vit_bakgrund_ar_vit(tmp_path):            # pixlar långt utanför masken == (255,255,255)
def test_suddig_bakgrund_ar_mjukare(tmp_path):     # variansen utanför masken < originalets
def test_tom_mask_ger_maskfel(tmp_path):            # pytest.raises(MaskFel)
def test_hel_mask_ger_maskfel(tmp_path):
@pytest.mark.modell
def test_rembg_hittar_ett_foremal(tmp_path):        # riktig modell: mörk rektangel på ljus bakgrund → maskandel 5–60 %
```

  `dst` får sluta på `.jpg` i verklig användning. Pixeltestet sparar som PNG för att JPEG inte ska ge falska fel. Registrera markören `modell` i pyproject.
- [ ] **Steg 2:** Kör `uv run --project bildfix pytest bildfix/tests/test_bakgrund.py -m "not modell" -v`. Förväntat: FAIL.
- [ ] **Steg 3:** Implementera `byt_bakgrund`, `MaskFel`, `rembg_segmenterare` (använder `rembg.new_session(modell)` och `rembg.remove(..., only_mask=True, session=…)`) och `hamta_modell`.
- [ ] **Steg 4:** Kör `pytest -m "not modell"`. Förväntat: PASS. Kör sedan `pytest -m modell` lokalt en gång (laddar ner ~170 MB). Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -m "bildfix bakgrund"`

### Uppgift 5: `bildfix jamfor`

**Filer:**
- Skapa: `bildfix/src/bildfix/jamfor.py`, `bildfix/tests/test_jamfor.py`

**Gränssnitt:**
- Skapar: `jamfor(bilder: list[Path], dst: Path, etiketter: list[str]) -> Path`. Bilderna läggs sida vid sida och skalas till höjden 800 px, med 20 px mellanrum och en etikett ovanför varje (till exempel "Före", "Efter", "Vit bakgrund"). Används för att visa användaren före och efter.

- [ ] **Steg 1: Skriv de felande testerna**

```python
def test_hojd_och_bredd(tmp_path):        # två bilder 400x300 och 300x300 → höjd 800 + etikettrad, bredd ≈ 1067 + 800 + 20
def test_fel_antal_etiketter(tmp_path):   # 2 bilder, 1 etikett → ValueError
def test_svenska_tecken_i_etikett(tmp_path):  # etiketten "Före" renderas utan undantag
```

- [ ] **Steg 2:** Kör testet. Förväntat: FAIL.
- [ ] **Steg 3:** Implementera med Pillows `ImageDraw` och `ImageFont.load_default(size=32)`.
- [ ] **Steg 4:** Kör testet. Förväntat: PASS.
- [ ] **Steg 5:** Commit: `git commit -m "bildfix jamfor"`

### Uppgift 6: Kommandoraden och `kontroll`

**Filer:**
- Skapa: `bildfix/src/bildfix/cli.py`, `bildfix/src/bildfix/kontroll.py`, `bildfix/tests/test_cli.py`

**Gränssnitt:**
- Konsumerar: `forbered`, `fixa`, `byt_bakgrund`, `rembg_segmenterare`, `MaskFel`, `hamta_modell`, `jamfor`.
- Skapar kommandona (används av skillsen i Uppgift 7–8):
  - `bildfix forbered IN UT [--max-sida 2560]`
  - `bildfix fixa IN UT [--vrid G] [--beskar V,T,H,B] [--ljus F] [--kontrast F] [--varme F]`
  - `bildfix bakgrund IN UT --stil suddig|vit [--styrka R]`
  - `bildfix jamfor UT IN1 IN2 … --etiketter "Före,Efter"`
  - `bildfix hamta-modell`
  - `bildfix kontroll` skriver JSON `{"python": "3.12.x", "heic": true, "modell": true}`
- Lyckas ett kommando skrivs utfilens absoluta sökväg på stdout och koden är 0. Fel ger ett svenskt meddelande på stderr och kod 1, utan stackspår.
- Skapar: `kontroll() -> dict[str, object]`.

- [ ] **Steg 1: Skriv de felande testerna** (anropar `main(argv)` direkt och fångar utdata med `capsys`)

```python
def test_fixa_via_cli(tmp_path, capsys):            # main(["fixa", src, ut, "--vrid", "3"]) == 0; stdout == str(ut.resolve())
def test_saknad_fil_ger_svenskt_fel(tmp_path, capsys):  # kod 1; "finns inte" i stderr; "Traceback" inte i stderr
def test_maskfel_ger_svenskt_fel(tmp_path, capsys, monkeypatch):  # falsk tom segmenterare → kod 1, svenskt meddelande
def test_kontroll_ger_json(capsys):                 # json.loads(stdout) har nycklarna python, heic, modell
def test_svensk_sokvag_i_cli(tmp_path, capsys):     # in- och utfil i "2026-12-12 Gräsklippare/" fungerar
```

- [ ] **Steg 2:** Kör testet. Förväntat: FAIL.
- [ ] **Steg 3:** Implementera med `argparse`. `main(argv: list[str] | None = None) -> int`. Sätt stdout/stderr till UTF-8 (`reconfigure(encoding="utf-8")`) för Windows.
- [ ] **Steg 4:** Kör hela sviten `-m "not modell"`. Förväntat: PASS. Pusha och kontrollera att CI är grön på Windows och macOS.
- [ ] **Steg 5:** Commit: `git commit -m "bildfix kommandorad och kontroll"`

### Uppgift 7: Skillen `installera` och README:ns installationsinstruktioner

**Filer:**
- Skapa: `skills/installera/SKILL.md`
- Ändra: `README.md` (ny sektion "Installationsinstruktioner för Claude"; prompten pekar dit i stället för på designen; markeringen "Under utveckling" tas bort när Uppgift 9 är klar)

**Gränssnitt:**
- Konsumerar: `bildfix kontroll`, `bildfix hamta-modell`, SnapToCursor-verktyget `request_photo`.
- Skapar: skillen `annons-assistent:installera`, som även `ny-annons` steg 0 hänvisar till när något saknas.

README:ns instruktioner för Claude, i ordning:
1. Installera pluginen: `/plugin marketplace add andidev/annons-assistent` och `/plugin install annons-assistent@annons-assistent`. Kan Claude inte köra dem själv, be användaren skriva in dem.
2. Kör skillen `annons-assistent:installera`.

Skillen `installera` på svenska:
1. Kontrollera uv (`uv --version`). Saknas det: installera med `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"` på Windows eller `curl -LsSf https://astral.sh/uv/install.sh | sh` på macOS, efter att ha frågat.
2. Kör `uv run --project <pluginens rot>/bildfix bildfix kontroll`. Är `modell` false: kör `bildfix hamta-modell` och säg att det är ~170 MB.
3. SnapToCursor: om verktygen `request_photo` saknas eller inte svarar, guida användaren till nedladdningen (https://github.com/andidev/snap-to-cursor/releases/latest), att para ihop mobilen med QR-koden och att starta om Claude-appen. Har användaren redan lagt till snaptocursor manuellt, säg att den egna posten kan tas bort eftersom pluginen har med den.
4. Claude i Chrome: om webbläsarverktygen saknas, guida till tillägget och anslutningen.
5. Provbild: `request_photo` med uppmaningen "Provbild: ta en bild på vad som helst". Bekräfta att den kom fram.
6. Säg vad som är klart och hur man startar ("Jag vill lägga upp en ny annons").

Pluginens rot är två nivåer upp från skillens baskatalog. Skillen ska säga det, så att Claude kan bygga sökvägen.

- [ ] **Steg 1:** Skriv skillen och README-sektionen.
- [ ] **Steg 2:** Kör `uv run --project bildfix pytest tests -v`. Förväntat: PASS (frontmatter och länkar).
- [ ] **Steg 3: Manuellt på Windows:** i en ny Code-session, klistra in README-prompten. Kontrollera att pluginen installeras, att uv och modellen kommer på plats, att SnapToCursor och Chrome hittas och att provbilden kommer fram. Notera i `docs/provning/` vad som krävde användaren och om `/plugin`-kommandona gick att köra.
- [ ] **Steg 4:** Samma sak på macOS.
- [ ] **Steg 5:** Commit: `git commit -m "Skillen installera och installationsinstruktioner"`

### Uppgift 8: Skillen `ny-annons`

**Filer:**
- Skapa: `skills/ny-annons/SKILL.md`, `skills/ny-annons/referens/bilder.md`, `referens/pris.md`, `referens/text.md`, `referens/blocket.md`

**Gränssnitt:**
- Konsumerar: alla `bildfix`-kommandon från Uppgift 6, `request_photo`, Claude i Chrome, skillen `installera`.

Innehåll, på svenska och med specens steg 0–7 som ryggrad:
- **SKILL.md:** frontmatter vars description triggar på "ny annons", "sälja", "lägga upp på Blocket". Sedan reglerna från Globala krav, ordagrant. Sedan flödet: varje steg gör jobbet, visar, väntar på ja/ändra/hoppa över och går vidare. "Hoppa över" och "klart" fungerar överallt. Föreslå och gå vidare; fråga inte om allt. Steg 0: kontrollera `request_photo` och Chrome (annars `installera`) och skapa annonsmappen.
- **bilder.md:** vilka bilder som föreslås (helhet rakt framifrån, typskylt/etikett, skador, baksida, tillbehör), normalt 2–5. Varje bild körs genom `forbered` till `original/NN.jpg`, och originalfilen från SnapToCursor ligger kvar. Claude tittar på bilden och väljer parametrar till `fixa`. Före och efter visas med `jamfor`, och jämförelsebilden visas för användaren (skicka den med SendUserFile om verktyget finns, annars öppna den i standardvisaren). Proffsvarianterna `bakgrund suddig` och `bakgrund vit` erbjuds en gång per annons. Vid `MaskFel`, säg det och fortsätt med grundfixen. Resultatet hamnar i `fixade/NN.jpg`.
- **pris.md:** Blocket (begärda priser, länkar), Tradera avslutade auktioner (slutpriser), nypris. En tabell med kolumnerna Pris, Skick, Typ och Länk. Ett förslag på intervall och ett pris med motivering. Användaren bestämmer.
- **text.md:** rubriken först. Tre beskrivningar: kort, mellan och utförlig. Skick enligt Blockets kategorier. Hämtning är alltid tillåten, och frakt frågas. Mall för `annons.md` (rubrik, beskrivning, skick, pris, plattform, bildordning, jämförelsetabell, datum).
- **blocket.md:** öppna "lägg in annons", be användaren logga in om det behövs och vänta, läs sidan live, fyll i alla fält, ladda upp `fixade/` i vald ordning (eller använd reservplanen från Uppgift 1). Lämna BankID och andra verifieringar till användaren. Stanna på granska-steget, säg vad det kostar och be användaren publicera själv. Klicka aldrig på knappar som publicerar, betalar eller köper tillval. Ta med det Uppgift 1 lärde om Blockets sidor som *tips*, inte som fasta regler.

- [ ] **Steg 1:** Skriv filerna.
- [ ] **Steg 2:** Kör `uv run --project bildfix pytest tests -v`. Förväntat: PASS (alla referenser finns).
- [ ] **Steg 3:** Commit: `git commit -m "Skillen ny-annons"`

### Uppgift 9: Slutprovning på Windows och macOS

**Filer:**
- Skapa: `docs/manuell-checklista.md`, `docs/provning/2026-12-xx-slutprovning.md`
- Ändra: `README.md` (ta bort "Under utveckling")

- [ ] **Steg 1:** Skriv checklistan. En rad per krav: svenska överallt, bildförslag, HEIC från iPhone, JPEG från Android, före/efter visas, varan oförändrad i bakgrundsvarianten, prisetiketter, tre textförslag, hämtning alltid och frakt frågad, ifyllt på Blocket, stopp på granska-steget, avgiften nämnd, ingen publicering, utkastet borttaget, `annons.md` sparad.
- [ ] **Steg 2:** Kör hela flödet med Anders Blocket-konto och Anders närvarande, på Windows med en Android-mobil. Ingen annons publiceras.
- [ ] **Steg 3:** Samma sak på macOS med en iPhone.
- [ ] **Steg 4:** Skriv resultaten i provningsfilen. Det som misslyckas åtgärdas i den skill eller det kommando som äger det, och den raden körs om.
- [ ] **Steg 5:** Ta bort "Under utveckling" i README:n. Commit: `git commit -m "Slutprovning fas 1"`
