import actions as act

class MCTS:
    def __init__(self, possible_actions, current_hand):
        self.possible_actions = possible_actions
        self.current_hand = current_hand

    def run(self, first_action):
        actions = act.Actions(self.possible_actions)
        self.possible_actions = actions.drop(first_action)
        print(self.possible_actions)
        self.reformat()
    
    def reformat(self):
        return 1


