import data_collection as dc
import random
def check_input(st):
    if  st.lower() == 'over' or  st.lower() == 'under':
        return True
    return False
def get_stat():
    options = ['PPG','RPG','APG']
    return options[random.randint(0,2)]
ledger = []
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

def start_game(name, scope, stat):
    start_dict = dc.main(name,scope)
    next_dict = dc.main(choose_player(),scope)
    ledger.append(start_dict)
    ledger.append(next_dict)
    print(f"{name} averages {start_dict[stat]} {stat}. Is {next_dict['name']} over or under?")
    choice = input('(Over / Under): ').strip()
    if not check_input(choice):
        start_game(name,scope,stat)
    if check_answer(choice,stat):
        print(
        f"""correct!
       {next_dict[name]} averages {next_dict[stat]} {stat}.
         """)
    else:
        print(
                f"""incorrect!
               {next_dict[name]} averages {next_dict[stat]} {stat}.
                 """)
 
def choose_player():
    player_name = dc.random_player()
    # print(player_name)
    if not dc.check_player(player_name):
        print('flopped')
        choose_player() 
    else: 
        return player_name
if __name__ == "__main__":
    start_game(str(choose_player()),'season',get_stat())