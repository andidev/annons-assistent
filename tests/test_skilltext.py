"""Innehållskrav på skilltexterna som inte får tappas."""
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent


def _las(relativ_sokvag: str) -> str:
    return (ROT / relativ_sokvag).read_text(encoding="utf-8")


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


def test_tidigare_annons_bara_pa_begaran():
    text = _las("skills/ny-annons/SKILL.md")
    assert "bara när användaren ber om det" in text
    assert "utan förval" in text


def test_gammal_mall_lases():
    assert "äldre mall" in _las("skills/ny-annons/SKILL.md")


def test_beskrivning_namner_tradera():
    huvud = _las("skills/ny-annons/SKILL.md").split("---", 2)[1]
    assert "Tradera" in huvud and "lägg samma" in huvud


def _avsnitt(text: str, rubrik: str) -> str:
    return text.split(rubrik, 1)[1].split("\n## ", 1)[0]


def test_frakt_som_inte_ryms_tar_bort_skickas_ur_texten():
    steg = _avsnitt(_las("skills/ny-annons/SKILL.md"), "## Steg 5b: Frakt")
    assert "Kan även skickas." in steg and "ta bort" in steg


def test_sajtraderna_har_eget_pris():
    mall = _las("skills/ny-annons/referens/text.md").split("## Mall för annons.md", 1)[1]
    for sajt in ("- Blocket:", "- Tradera:"):
        rad = mall.split(sajt, 1)[1].split("\n", 1)[0]
        assert "pris" in rad, sajt
    omlagg = _avsnitt(_las("skills/ny-annons/SKILL.md"), "## Lägg en tidigare annons")
    assert "Ändra inte `Pris`" in omlagg


def test_omlaggning_till_tradera_far_bada_sajter_regeln():
    omlagg = _avsnitt(_las("skills/ny-annons/SKILL.md"), "## Lägg en tidigare annons")
    assert "ligger ute" in omlagg and "På båda sajterna" in omlagg


def test_reglerna_galler_bada_sajterna():
    regler = _avsnitt(_las("skills/ny-annons/SKILL.md"), "## Regler")
    assert "Förhandsgranska" in regler and "auktion" in regler and "villkor" in regler


def test_omlaggning_gor_bara_steg_0_1_till_3():
    omlagg = _avsnitt(_las("skills/ny-annons/SKILL.md"), "## Lägg en tidigare annons")
    assert "punkt 1–3" in omlagg and "Spara inte `plattform`" in omlagg
