class Actions:
    def __init__(self, possible_actions):
        self.possible_actions = possible_actions

    def drop(self, action):
        self.possible_actions = [lst for lst in self.possible_actions if lst != action]
        self.possible_actions = [[tile for tile in sublist if tile not in set(action)] for sublist in self.possible_actions]
        return self.possible_actions


