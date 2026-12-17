# Free Style Investigation: Over/Under

[![NBA Tests](https://github.com/ew846-ux/nba-freestyle-investigation/actions/workflows/tests.yml/badge.svg)](https://github.com/ew846-ux/nba-freestyle-investigation/actions/workflows/tests.yml)

NBA Over/Under is a command-line trivia game that uses real NBA statistics. You see one active player's per-game average and guess whether a second active player's average is higher or lower.

## Installation

You'll need [Git](https://git-scm.com/downloads), [Anaconda](https://www.anaconda.com/download), and an internet connection to retrieve player statistics. Use Terminal on macOS or Linux, or Anaconda Prompt on Windows.

### 1. Clone the repository

```bash
git clone https://github.com/ew846-ux/nba-freestyle-investigation.git
cd nba-freestyle-investigation
```

Run the remaining commands from this folder, where you'll find `over_under.py` and `requirements.txt`.

### 2. Create and activate a Conda environment

```bash
conda create -n nba-game python=3.12
conda activate nba-game
```

### 3. Install dependencies with pip

```bash
python -m pip install -r requirements.txt
```

**Environment variables**  
No environment variables or local `.env` file  required.

## Run the game

```bash
python over_under.py
```

1. Type `season` for current-season averages or `career` for career averages.
2. The game randomly selects points (PPG), rebounds (RPG), or assists (APG) per game. The category stays the same throughout your streak.
3. Type `over` if you think the second player's average is higher, or `under` if you think it's lower. Your score gets higher with each correct guess in a row!
4. After the game ends, enter `y` to choose a mode and play again or `n` to quit.

### Scores and leaderboard

The game appends your score and mode to `nba_scores.csv` and displays the three highest scores across both modes. Scores stay on your computer. Everyone using the same CSV shares the leaderboard.

The repository includes a score file. To start with an empty leaderboard, rename it to `nba_scores_backup.csv` before playing. The game creates a new `nba_scores.csv` when it saves your next result.

To view the leaderboard without starting a game, run:

```bash
python leaderboard.py
```

## Run the tests

With the Conda environment active, run the following command from the project folder.

```bash
python -m pytest -v test/
```

The nine tests in `test/test_nba.py` check input validation, answer scoring, player selection, per-game averages, zero games played, and leaderboard sorting. The tests can be run offline, as they use generated NBA responses and a temporary CSV.

[GitHub Actions](https://github.com/ew846-ux/nba-freestyle-investigation/actions/workflows/tests.yml) runs the same command on pushes and pull requests
