import data_collection as dc
import leaderboard as lb
import random
ledger = [0,0]
counter = 0
def update_counter(reset=False):
    global counter
    if reset:
        counter = 0
        return
    counter +=1
def check_input(st):
    """Returns false if invalid input."""
    if  st.lower() == 'over' or  st.lower() == 'under':
        return True
    return False
def get_stat():
    options = ['PPG','RPG','APG']
    return options[random.randint(0,2)]
def check_answer(ch,stat):
        """Checks if guess is correct / incorrect."""
        first_stat, next_stat = ledger[0][stat], ledger[1][stat]
        if ch == 'over':
            if first_stat <= next_stat:
                # print ('correct!')
                return True
            else: 
                # print('incorrect!')
                return False
        if ch == 'under':
            if first_stat >= next_stat:
                # print ('correct!')
                return True
            else: 
                # print('incorrect!')
                return False

def update_ledger(first, second):
    ledger[0] = first
    ledger[1] = second
def start_game(name, scope, stat):
    start_dict = dc.main(name)
    next_dict = dc.main(choose_player(),scope)
    update_ledger(start_dict,next_dict)
   
    # for ledge in ledger: uncomment to put in cheat mode
    #     print(ledge)
    print(f"{name} averages {start_dict[stat]} {stat}. Is {next_dict['name']} over or under?")
    choice = input('(Over / Under): ').strip().lower()
    while not check_input(choice):
        choice = input('invalid response! please select "over" or "under" ').strip().lower()
    if not check_input(choice):
        start_game(name,scope,stat)
    if check_answer(choice,stat):
        update_counter()
        print(
        f"""correct!
{next_dict['name']} averages {next_dict[stat]} {stat}.
counter: {counter}
         """)
        start_game(next_dict['name'],scope,stat)
    else:
        print(
                f"""incorrect!
               {next_dict['name']} averages {next_dict[stat]} {stat}.
final score: {counter}
                 """)
    update_counter(True)
    play = input('Would you like to continue? (y/n)')
    if play.lower() == 'y':
        start_game(str(choose_player()),'season', str(get_stat()))
    else: return
# def choose_player():
#     # if n % 7:
#     #     player_name = dc.random_player() 
#     # else:
#     #     player_name = 'AK Okereke'
#     # print(player_name)
#     player_name = dc.random_player() 
#     if  dc.check_player(player_name):
#         return player_name
#     else: 
#         print(f'{player_name} flopped')
#         choose_player() 
def choose_player():
    """Select a random active player with available statistics."""

    for n in range(10):
        player_name = dc.random_player()

        if dc.check_player(player_name):
            return player_name

<<<<<<< Updated upstream
    raise RuntimeError("Unable to find a player with available stats.")
=======
    
    #     if dc.check_player(player_name):
    #         return player_name

    # raise RuntimeError("Unable to find a player with available stats.")
def main():
    """Triggers start_game and replays game"""
    while True:
        scope = pick_scope()
        score = start_game(scope, get_stat())
        lb.save_score(score, scope.title())
        lb.display_leaderboard()
        replay = input("\nPlay again? (y/n): ").strip().lower()
        while replay not in ("y", "n"):
            replay = input("Please enter y or n: ").strip().lower()
        if replay in ("n", "no"):
            break
>>>>>>> Stashed changes
if __name__ == "__main__":
    start_game(choose_player(), "season", get_stat())