import csv
from pathlib import Path

scores_file = Path(__file__).with_name("nba_scores.csv")


def save_score(score, mode):
    """Save score and mode to csv file."""
    with scores_file.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["score", "mode"])
        writer.writerow([score, mode])

def display_leaderboard():
    """Print top three scores across season and career games."""
    scores = []
    if scores_file.exists():
        with scores_file.open(newline="", encoding="utf-8") as file:
            scores = list(csv.DictReader(file))

    if not scores:
        return

    scores.sort(key=lambda row: int(row["score"]), reverse=True)

    print("\nTop Scores:\n")
    for rank, row in enumerate(scores[:3], start=1):
        print(f"{rank}. {row['score']} | {row['mode']} mode")


if __name__ == "__main__":
    display_leaderboard()