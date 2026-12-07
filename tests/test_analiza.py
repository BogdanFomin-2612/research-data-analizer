import pandas as pd
from analiza import podstawowe_statystyki


def test_pusty_dataframe(capsys):
    df = pd.DataFrame()

    podstawowe_statystyki(df)

    komunikat = capsys.readouterr().out

    assert "Najpierw wczytaj dane z pliku CSV." in komunikat


def test_brak_danych(capsys):
    podstawowe_statystyki(None)

    komunikat = capsys.readouterr().out

    assert "Najpierw wczytaj dane z pliku CSV." in komunikat


def test_podstawowe_statystyki(capsys):
    df = pd.DataFrame(
        {
            "temp_min": [10, 12],
            "temp_max": [20, 22],
            "wilgotnosc": [60, 80],
            "opady": [2, 4],
        }
    )

    podstawowe_statystyki(df)

    komunikat = capsys.readouterr().out

    assert "Liczba pomiarów: 2" in komunikat
    assert "Średnia temperatura minimalna: 11.00 °C" in komunikat
