# Research Data Analyzer

A Python console application for loading, viewing and analyzing weather data stored in CSV files.

## Features

- choose and load a CSV file from the `data/` folder,
- preview the first 10 rows and see dataset info (number of records, number of columns, column names),
- basic statistics:
  - number of measurements,
  - average maximum and minimum temperature,
  - average humidity,
  - total precipitation,
- colored console messages (`termcolor`).

## Project structure

```
.
├── main.py              # application entry point
├── interfejs.py         # console menu and option handling
├── dane.py              # loading and displaying CSV data
├── analiza.py           # statistics calculation
├── data/                # CSV files with weather data
│   ├── pogoda_2025_07.csv
│   └── pogoda_2025_08.csv
├── tests/               # unit tests (pytest)
├── .github/workflows/   # automated tests in GitHub Actions
└── requirements.txt     # dependencies
```

## Data format

CSV files in the `data/` folder should contain these columns:

| column       | description                  |
|--------------|------------------------------|
| `data`       | measurement date (YYYY-MM-DD)|
| `miasto`     | city name                    |
| `temp_min`   | minimum temperature [°C]     |
| `temp_max`   | maximum temperature [°C]     |
| `wilgotnosc` | humidity [%]                 |
| `opady`      | precipitation [mm]           |

Example:

```csv
data,miasto,temp_min,temp_max,wilgotnosc,opady
2025-07-01,Szczecin,13.9,22.7,86,0.0
2025-07-01,Warszawa,16.8,25.8,64,0.0
```

## Installation

Requires Python 3.12 or newer.

```bash
git clone https://github.com/BogdanFomin-2612/research-data-analizer.git
cd research-data-analizer

python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The program interface is in Polish. Main menu:

```
RESEARCH DATA ANALYZER
1. Wczytaj dane z pliku CSV      (Load data from a CSV file)
2. Wyświetl dane                 (Display data)
3. Analizuj dane pogodowe        (Analyze weather data)
0. Zakończ program               (Exit)
```

Choose option `1` first and pick a file. After that you can view the data (`2`) or calculate statistics (`3`).

## Tests

```bash
python -m pytest -v
```

Tests also run automatically in GitHub Actions on every push to the `main` branch.

## Technologies

- Python
- pandas
- termcolor
- pytest
- GitHub Actions
