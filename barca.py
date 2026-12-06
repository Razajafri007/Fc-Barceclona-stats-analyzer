import csv
with open('laliga.csv', newline="",encoding="utf-8-sig")  as file:
    reader = csv.DictReader(file)
    count = 0
    for row in reader:
        print(f"{row['Date']}: {row['HomeTeam']} {row['FTHG']}-{row['FTAG']} {row['AwayTeam']}")
        count += 1
        if count == 5:
            break

def result_letter(goals_for, goals_against):
    """
    >>> result_letter(3, 1)
    'W'
    >>> result_letter(1, 2)
    'L'
    >>> result_letter(2, 2)
    'D'
    """
    if goals_for > goals_against:
        return "W"
    if goals_for < goals_against:
        return "L"
    return "D"
POINTS = {"W": 3, "D": 1, "L": 0}
scores = [(3,1), (1,2), (2,2)]
for goals_for, goals_against in scores:
    letter = result_letter(goals_for, goals_against)
    points = POINTS[letter]
    print(f"{goals_for}-{goals_against}: {letter} ({points} points)")   
    