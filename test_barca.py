import pytest

from barca import AwayMatch, HomeMatch, Match, read_matches, result_letter


def test_result_letter():
    assert result_letter(3, 1) == "W"
    assert result_letter(2, 2) == "D"
    assert result_letter(1, 2) == "L"


def test_match_rejects_bad_date():
    with pytest.raises(ValueError):
        Match("2025-10-26", "Real Madrid", 2, 1)


def test_match_rejects_negative_goals():
    with pytest.raises(ValueError):
        Match("26/10/2025", "Real Madrid", -1, 0)


def test_home_and_away_descriptions():
    home = HomeMatch("26/10/2025", "Real Madrid", 3, 1)
    away = AwayMatch("26/10/2025", "Real Madrid", 3, 1)

    assert home.describe() == "Barcelona 3-1 Real Madrid"
    assert away.describe() == "Real Madrid 1-3 Barcelona"


def test_read_matches_keeps_only_valid_barcelona_matches(tmp_path):
    path = tmp_path / "matches.csv"
    path.write_text(
        "Date,HomeTeam,AwayTeam,FTHG,FTAG\n"
        "26/10/2025,Barcelona,Real Madrid,3,1\n"
        "27/10/2025,Valencia,Sevilla,2,0\n"
        "02/11/2025,Barcelona,Valencia,,\n",
        encoding="utf-8",
    )

    matches = list(read_matches(str(path)))

    assert len(matches) == 1
    assert matches[0].describe() == "Barcelona 3-1 Real Madrid"