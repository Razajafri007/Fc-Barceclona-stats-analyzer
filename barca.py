import re
DATE_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")
TEAM = "Barcelona"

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
class Match:
    venue = "Neutral"
    def __init__(self, date, opponent, goals_for, goals_against):
        if not DATE_RE.match(date):
            raise ValueError(f"bad date: {date}")
        if goals_for < 0 or goals_against < 0:
            raise ValueError("goals cannot be negative")
        self.date = date
        self.opponent = opponent
        self.goals_for = goals_for
        self.goals_against = goals_against

    def result(self):
        return result_letter(self.goals_for, self.goals_against)

    def points(self):
        return POINTS[self.result()]

    def describe(self):
        return f"{TEAM} {self.goals_for}-{self.goals_against} {self.opponent}" 

class HomeMatch(Match):
    venue = "Home"
class AwayMatch(Match):
    venue = "Away"
    def describe(self):
        return f"{self.opponent} {self.goals_against}-{self.goals_for} {TEAM}"    
    
if __name__ == "__main__":
    m = Match("26/10/2025", "Girona", 3, 1)
    print(m.describe())
    print(m.result())
    print(m.points())
    matches = [
        HomeMatch("26/10/2025", "Girona", 3, 1),
        AwayMatch("26/10/2025", "Girona", 3, 1),
    ]
    for m in matches:
        print(m.venue, "|", m.describe(), "|", m.result(), m.points())


    