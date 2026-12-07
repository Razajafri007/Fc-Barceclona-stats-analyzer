import csv
import re  
import numpy as np

DATE_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")
TEAM = "Barcelona"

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
def read_matches(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["HomeTeam"] != TEAM and row["AwayTeam"] != TEAM:
                continue
            try:
                home_goals = int(row["FTHG"])
                away_goals = int(row["FTAG"])
                if row["HomeTeam"] == TEAM:
                    yield HomeMatch(row["Date"], row["AwayTeam"], home_goals, away_goals)
                else:
                    yield AwayMatch(row["Date"], row["HomeTeam"], away_goals, home_goals)
            except ValueError as err:
                print(f"Skipping {row['Date']}: {err}")
def record_by_venue(matches):
    table = {}
    for m in matches:
        record = table.setdefault(m.venue, {"W": 0, "D": 0, "L": 0})
        record[m.result()] += 1
    return table


def opponents(matches):
    return sorted({m.opponent for m in matches})


def form_guide(matches, n=5):
    return " ".join(m.result() for m in matches[-n:])

def goal_stats(matches):
    goals_for = np.array([m.goals_for for m in matches], dtype=int)
    goals_against = np.array([m.goals_against for m in matches], dtype=int)
    match_count = len(matches)

    return {
        "matches": match_count,
        "goals_for": int(goals_for.sum()),
        "goals_against": int(goals_against.sum()),
        "avg_for": round(float(goals_for.mean()), 2) if match_count else 0.0,
        "avg_against": round(float(goals_against.mean()), 2) if match_count else 0.0,
        "clean_sheets": int((goals_against == 0).sum()),
    }

if __name__ == "__main__":
    matches = list(read_matches("laliga.csv"))
    print("Matches loaded:", len(matches))
    print("Record:", record_by_venue(matches))
    print("Opponents:", opponents(matches))
    print("Form (last 5):", form_guide(matches))
    print("Total points:", sum(m.points() for m in matches))
    print("Goal stats:", goal_stats(matches))