import data_collection as dc
import leaderboard as lb
import random

def pick_scope():
    """Selects season / career scope"""
    print("      NBA OVER / UNDER")
    print("================================")
    print("""Guess whether the next player's
    average is higher or lower""")
    print("================================")
    print("Season")
    print("Career")
    while True:
        choice = input("Choose season or career: ").strip().lower()
        if choice == 'season':
            return "season"
        if choice == 'career':
            return "career"
        print("Please enter 'season' or 'career'.")
def check_input(st):
    """Checks player's over/under selection"""
    if  st.lower() == 'over' or  st.lower() == 'under':
        return True
    return False
def get_stat():
    """Randomly chooses PPG, RPG, APG as options"""
    options = ['PPG','RPG','APG']
    return options[random.randint(0,2)]
def check_answer(ch, first_stat, next_stat):
        """Checks if guess is correct / incorrect"""
        ch = ch.strip().lower()
        if ch == 'over':
            if first_stat <= next_stat:
                return True
            else: 
                return False
        if ch == 'under':
            if first_stat >= next_stat:
                return True
            else: 
                return False


def start_game(scope, stat):
    """Starts game and tracks score"""
    try:
        score = 0
        first = choose_player(scope, stat)
        while True:
            second = choose_player(scope, stat, first)
            print(f"Score: {score}")
            print(f"{first['name']} averages {first[stat]:.1f} {stat}.")
            choice = input(f"Is {second['name']} over or under? ")
            while not check_input(choice):
                choice = input("Please enter 'over' or 'under': ")

            correct = check_answer(choice, first[stat], second[stat])
            print("Correct!" if correct else "Incorrect!")
            print(f"{second['name']} averages {second[stat]:.1f} {stat}.")
            if not correct:
                break

            score += 1
            first = second
    except RuntimeError as error:
        print(error)
        return None

    print(f"Final score: {score}")
    return score    
def choose_player(scope, stat, first=None):
    """Select a random active player with available statistics"""
    for n in range(10):
        player_name = dc.random_player()
        if first is not None and player_name == first["name"]:
            continue
        player = dc.main(player_name, scope)
        if player is None:
            continue
        if first is None or (
            player["name"] != first["name"] and player[stat] != first[stat]
        ):
            return player

    raise RuntimeError("Unable to retrieve player statistics. Please try again.")
def main():
    """Triggers start_game and replays game"""
    while True:
        scope = pick_scope()
        score = start_game(scope, get_stat())

        if score is not None:
            lb.save_score(score, scope.title())
            lb.display_leaderboard()
        replay = input("\nPlay again? (y/n): ").strip().lower()
        while replay not in ("y", "n"):
            replay = input("Please enter y or n: ").strip().lower()
        if replay in ("n", "no"):
            break
if __name__ == "__main__":
    main()