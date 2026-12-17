import csv
from unittest.mock import Mock

import pandas as pd
import pytest

import data_collection as dc
import leaderboard as lb
import over_under as game

@pytest.fixture(autouse=True)
def offline_game(monkeypatch, tmp_path):
    """Runs test without hitting NBA endpoint and affecting personal scores."""
    monkeypatch.setattr(lb, "scores_file", tmp_path / "nba_scores.csv")
    endpoint = Mock(side_effect=lambda **kwargs: pytest.fail("Unexpected NBA request"))
    monkeypatch.setattr(dc.playercareerstats, "PlayerCareerStats", endpoint)

def test_guess_validation():
    assert game.check_input("over")
    assert game.check_input("UNDER")
    assert not game.check_input("")
    assert not game.check_input("maybe")
    assert not game.check_input("123")


def test_answer_direction():
    assert game.check_answer("over", 15, 20)
    assert game.check_answer("under", 20, 15)
    assert not game.check_answer("over", 20, 15)
    assert not game.check_answer("under", 15, 20)

def test_invalid_mode_then_valid_mode(monkeypatch):
    answers = iter(["", "playoffs", " CAREER "])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    assert game.pick_scope() == "career"

def test_no_eligible_players(monkeypatch):
    monkeypatch.setattr(dc, "random_player", lambda: "A")
    missing = Mock(return_value=None)
    monkeypatch.setattr(dc, "main", missing)
    with pytest.raises(RuntimeError):
        game.choose_player("career", "APG")
    assert missing.call_count == 10

def test_unknown_player(monkeypatch):
    monkeypatch.setattr(dc.players, "find_players_by_full_name", lambda name: [])
    assert dc.main("") is None
    assert dc.main("Unknown Player") is None


def test_per_game_averages(monkeypatch):
    monkeypatch.setattr(dc, "pick_player", lambda name: {"id": 1, "full_name": name})
    # Three games with 50 points, 15 rebounds and 10 assists in total.
    monkeypatch.setattr(dc, "fetch_stats", lambda *args: ("Career", 3, 50, 15, 10))
    assert dc.main("A", "career") == {"name": "A", "PPG": 16.7, "RPG": 5.0, "APG": 3.3}


def test_zero_games(monkeypatch):
    monkeypatch.setattr(dc, "pick_player", lambda name: {"id": 1, "full_name": name})
    monkeypatch.setattr(dc, "fetch_stats", lambda *args: ("Career", 0, 0, 0, 0))
    assert dc.main("A", "career") is None

def test_missing_score_file():
    lb.display_leaderboard()
    assert not lb.scores_file.exists()

def test_top_scores(capsys):
    for score in [2, 9, 12, 4, 10, 7]:
        lb.save_score(score, "Season")
    lb.display_leaderboard()
    lines = capsys.readouterr().out.splitlines()
    ranks = [line.split("|")[0].strip() for line in lines if "|" in line]
    assert ranks == ["1. 12", "2. 10", "3. 9"] 