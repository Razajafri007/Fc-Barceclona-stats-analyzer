# Barça Stats Analyzer

A command-line Python tool that reads La Liga results from a CSV file, extracts FC Barcelona's matches, and produces statistics, text and JSON reports, and charts.
## Sample output

![Barcelona season report showing match results, goals, and cumulative points](barca_report.png)

> Unofficial fan project with no affiliation with FC Barcelona or La Liga.
## Project background

I built Barça Stats Analyzer to apply concepts from Units 1–4 of my first-semester college Python course in one project. It combines Python fundamentals, file handling, functional programming, and object-oriented programming to analyze La Liga match data.
## Features

- Reads match data from CSV and skips invalid rows
- Win, draw, and loss records, total points, and recent form
- Home and away breakdowns
- Goal averages and clean-sheet counts with NumPy
- Three-panel chart report with Matplotlib
- Text and JSON reports
- Tests with pytest and doctest

## Setup

```text
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Get the data

Download the [La Liga season CSV](https://www.football-data.co.uk/mmz4281/2526/SP1.csv) and save it as `laliga.csv` in the project folder.

## Usage

```text
python barca.py laliga.csv
python barca.py laliga.csv --venue home
python barca.py laliga.csv --venue away --last 3
```

## Tests

```text
python -m pytest
python -m doctest barca.py -v
```

## Python concepts used

CSV, JSON, and text files, functions, dictionaries, sets, tuples, classes, inheritance, polymorphism, generators, closures, decorators, lambda, map, filter, reduce, zip, regular expressions, argparse, NumPy, Matplotlib, exceptions, pytest, doctest, and virtual environments.

## Data

Match data comes from football-data.co.uk.
## Acknowledgments

I used Claude (Anthropic) and  ChatGPT (OpenAI) for understanding Python concepts, reviewing code, and troubleshooting, it helped me when i got stuck in errors.
## License

MIT. See [LICENSE](LICENSE).