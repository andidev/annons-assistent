from bildfix.kontroll import kontroll


def _hem(monkeypatch, tmp_path):
    monkeypatch.delenv("U2NET_HOME", raising=False)
    monkeypatch.delenv("XDG_DATA_HOME", raising=False)
    monkeypatch.setenv("REMBG_HOME", str(tmp_path))


def test_modell_saknas(monkeypatch, tmp_path):
    _hem(monkeypatch, tmp_path)
    assert kontroll()["modell"] is False


def test_modell_finns_dar_rembg_sparar_den(monkeypatch, tmp_path):
    _hem(monkeypatch, tmp_path)
    mapp = tmp_path / "models" / "isnet-general-use"
    mapp.mkdir(parents=True)
    (mapp / "isnet-general-use.onnx").write_bytes(b"x")
    assert kontroll()["modell"] is True
