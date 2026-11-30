import data_collection as dc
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
    update_counter()
    for ledge in ledger:
        print(ledge)
    print(f"{name} averages {start_dict[stat]} {stat}. Is {next_dict['name']} over or under?")
    choice = input('(Over / Under): ').strip()
    while not check_input(choice):
        choice = input('invalid response! please select "over" or "under" ')
    if not check_input(choice):
        start_game(name,scope,stat)
    if check_answer(choice,stat):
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
def choose_player(n):
    if n % 7:
        player_name = dc.random_player() 
    else:
        player_name = 'AK Okereke'
    # print(player_name)
    if  dc.check_player(player_name):
        return player_name
    else: 
        print(f'{player_name} flopped')
        choose_player(2) 
    
# start_game(str(choose_player()),'season', str(get_stat()))
# for n in range(36):
#     print(choose_player(n))