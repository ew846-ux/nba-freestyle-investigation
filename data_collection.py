

from datetime import date

from nba_api.stats.static import players
from nba_api.stats.endpoints import playercareerstats


def current_season_id():
    """NBA season string, e.g. 'Nov 2026' -> '2026-27'. Season starts in October."""
    today = date.today()
    start = today.year if today.month >= 10 else today.year - 1
    return f"{start}-{str(start + 1)[-2:]}"


def pick_player(name):
    """Find a player by name; if several match, let the user choose."""
    matches = players.find_players_by_full_name(name)
    if not matches:
        return None
    if len(matches) == 1:
        return matches[0]

    print("\nMultiple players found:")
    for i, p in enumerate(matches, start=1):
        status = "active" if p["is_active"] else "retired"
        print(f"  {i}. {p['full_name']} ({status})")
    while True:
        choice = input("Pick a number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(matches):
            return matches[int(choice) - 1]
        print("Invalid choice, try again.")


def pick_scope():
    """Ask whether to use the current season or the whole career."""
    print("\nWhich stats do you want?")
    print(f"  1. Current season ({current_season_id()})")
    print("  2. Entire career")
    while True:
        choice = input("Pick 1 or 2: ").strip()
        if choice in ("1", "2"):
            return "season" if choice == "1" else "career"
        print("Invalid choice, try again.")


def fetch_stats(player_id, scope):
    """Return (label, games, points, rebounds, assists) or None if no data."""
    stats = playercareerstats.PlayerCareerStats(
        player_id=player_id, per_mode36="Totals", timeout=30
    )
    season_df, career_df = stats.get_data_frames()[0], stats.get_data_frames()[1]

    if scope == "career":
        if career_df.empty:
            return None
        row = career_df.iloc[0]
        label = "Career"
    else:
        season_id = current_season_id()
        rows = season_df[season_df["SEASON_ID"] == season_id]
        if rows.empty:
            return None
        # Traded players have one row per team plus a combined "TOT" row
        total_row = rows[rows["TEAM_ABBREVIATION"] == "TOT"]
        row = (total_row if not total_row.empty else rows).iloc[0]
        label = f"{season_id} season"

    return label, int(row["GP"]), int(row["PTS"]), int(row["REB"]), int(row["AST"])


def main():
    name = input("Enter a player's name: ").strip()
    if not name:
        print("No name entered.")
        return

    player = pick_player(name)
    if player is None:
        print(f"No player found matching '{name}'.")
        return

    scope = pick_scope()

    try:
        result = fetch_stats(player["id"], scope)
    except Exception as e:
        print(f"Could not fetch stats (NBA API may be blocking or timing out): {e}")
        return

    if result is None:
        what = "current season" if scope == "season" else "career"
        print(f"No {what} stats found for {player['full_name']}.")
        return

    label, gp, pts, reb, ast = result
    if gp == 0:
        print(f"{player['full_name']} has not played any games ({label}).")
        return

    print(f"\n{label} stats for {player['full_name']}:")
    print([
        f"Points per game: {pts / gp:.1f}",
        f"Rebounds per game: {reb / gp:.1f}",
        f"Assists per game: {ast / gp:.1f}",
    ])


if __name__ == "__main__":
    main()