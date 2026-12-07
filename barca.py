import csv
import re  
import numpy as np
import time
from functools import reduce, wraps
import matplotlib.pyplot as plt
import argparse
import json



DATE_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")
TEAM = "Barcelona"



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
def make_big_win_checker(margin):
    def is_big_win(match):
        goal_difference = match.goals_for - match.goals_against
        return goal_difference >= margin

    return is_big_win


def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timed] {func.__name__} took {elapsed:.6f} seconds")
        return result

    return wrapper


@timed
def load(path):
    return list(read_matches(path))

def make_charts(matches, outfile="barca_report.png", show=False):
    letters = [match.result() for match in matches]
    result_counts = [letters.count("W"), letters.count("D"), letters.count("L")]

    stats = goal_stats(matches)
    points_per_match = [match.points() for match in matches]
    cumulative_points = np.cumsum(points_per_match)
    match_numbers = range(1, len(matches) + 1)

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))

    axes[0].set_title("Match results")
    if matches:
        axes[0].pie(
            result_counts,
            labels=["Wins", "Draws", "Losses"],
            autopct="%1.0f%%",
        )
    else:
        axes[0].text(0.5, 0.5, "No matches", ha="center", va="center")
        axes[0].set_axis_off()

    axes[1].bar(
        ["Scored", "Conceded"],
        [stats["goals_for"], stats["goals_against"]],
    )
    axes[1].set_title("Season goals")
    axes[1].set_ylabel("Goals")

    axes[2].plot(match_numbers, cumulative_points, marker="o")
    axes[2].set_title("Cumulative points")
    axes[2].set_xlabel("Match number")
    axes[2].set_ylabel("Points")
    axes[2].grid(True)

    fig.tight_layout()
    fig.savefig(outfile)

    if show:
        plt.show()

    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Analyze Barcelona match results")
    parser.add_argument("csv_file")
    parser.add_argument("--venue", choices=["all", "home", "away"], default="all")
    parser.add_argument("--last", type=int, default=5)
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()

    matches = load(args.csv_file)
    if args.venue != "all":
        matches = list(filter(lambda m: m.venue.lower() == args.venue, matches))

    if not matches:
        print("No matches found for the selected venue.")
        return

    stats = goal_stats(matches)
    total_points = sum(m.points() for m in matches)

    wins = (m for m in matches if m.result() == "W")
    biggest_win = max(
        wins,
        key=lambda m: m.goals_for - m.goals_against,
        default=None,
    )
    biggest_win_text = biggest_win.describe() if biggest_win else "No wins"

    lines = [
        f"Record by venue: {record_by_venue(matches)}",
        f"Opponents: {', '.join(opponents(matches))}",
        f"Form (last {args.last}): {form_guide(matches, args.last)}",
        "Goal statistics:",
        *[f"{name}: {value}" for name, value in stats.items()],
        f"Total points: {total_points}",
        f"Biggest win: {biggest_win_text}",
    ]
    print("\n".join(lines))

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("Barcelona Match Report\n")
        file.write("\n".join(lines) + "\n")

    with open("report.txt", encoding="utf-8") as file:
        print(file.read())

    with open("summary.json", "w", encoding="utf-8") as file:
        json.dump(stats, file, indent=2)

    with open("summary.json", encoding="utf-8") as file:
        saved_stats = json.load(file)
    print("JSON matches goal statistics:", saved_stats == stats)

    make_charts(matches, show=args.show)


if __name__ == "__main__":
    main()