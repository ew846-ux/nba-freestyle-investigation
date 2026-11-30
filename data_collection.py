

from datetime import date

from nba_api.stats.static import players
from nba_api.stats.endpoints import playercareerstats
import random

def random_player():
    """Returns the full name of a random active NBA player"""
    active = players.get_active_players()
    return str(random.choice(active)['full_name'])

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
def check_player(player_name):
    # player_id = dc.pick_player(player_name)
    # if not dc.fetch_stats(player_id,'season'):
    #     # print(f'{player_name} flopped')
    #     return
    # # if not dc.pick_player(player_name):
    # #     return
    # else:
    #     return True
    """Return True if the named player has stats for the current season, else False."""
    matches = players.find_players_by_full_name(player_name)
    if not matches:
        return False
    else: 
        return True

# def pick_scope():
#     """Ask whether to use the current season or the whole career."""
#     print("\nWhich stats do you want?")
#     print(f"  1. Current season ({current_season_id()})")
#     print("  2. Entire career")
#     while True:
#         choice = input("Pick 1 or 2: ").strip()
#         if choice in ("1", "2"):
#             return s if choice == "1" else "career"
#         print("Invalid choice, try again.")


def fetch_stats(player_id, scope):
    """Return PPG, RPG, & APG; or None if no data."""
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


def main(name: str, scope: str = 'season'):
    """Returns dictionary with player's PPG, RPG, and APG."""
    # name = input("Enter a player's name: ").strip()
    if not name:
        # print("No name entered.")
        return "No name entered."

    player = pick_player(name)
    if player is None:
        # print(f"No player found matching '{name}'.")
        return f"No player found matching '{name}'."

    # scope = pick_scope()
    try:
        result = fetch_stats(player["id"], scope)
    except Exception as e:
        print(f"Could not fetch stats: {e}")
        return

    if result is None:
        what = "current season" if scope == "season" else "career"
        print(f"No {what} stats found for {player['full_name']}.")
        return

    label, gp, pts, reb, ast = result
    if gp == 0:
        # print(f"{player['full_name']} has not played any games ({label}).")
        return f"{player['full_name']} has not played any games ({label})."
    
    # print(f"\n{label} stats for {player['full_name']}:")
    # print([
    #     f"Points per game: {pts / gp:.1f}",
    #     f"Rebounds per game: {reb / gp:.1f}",
    #     f"Assists per game: {ast / gp:.1f}",
    # ])
    stats_dict = {
            'name': player['full_name'],
            'PPG': float(f'{pts / gp:.1f}'),
            'RPG': float(f'{reb / gp:.1f}'),
            'APG': float(f'{ast / gp:.1f}'),
        }
    return stats_dict

