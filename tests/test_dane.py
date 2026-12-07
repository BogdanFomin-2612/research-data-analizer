import pandas as pd
from dane import wczytaj_dane

def test_wczytaj_dane_brak_plikow(tmp_path, monkeypatch, capsys):
    folder = tmp_path / "data"
    folder.mkdir()

    monkeypatch.chdir(tmp_path)

    wynik = wczytaj_dane()
    komunikat = capsys.readouterr().out

    assert wynik is None
    assert "Brak plików CSV w folderze data." in komunikat

def test_wczytaj_dane(tmp_path, monkeypatch):
    folder = tmp_path / "data"
    folder.mkdir()

    plik = folder / "pogoda.csv"
    plik.write_text(
        "miasto,temp_min\nGdańsk,20\nKraków,21",
        encoding = "utf-8"
    )

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("builtins.input", lambda _: "1")

    df = wczytaj_dane()
    assert df is not None