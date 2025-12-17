import runs
import sets

class State:
    def __init__(self, board_tiles, my_tiles):
        self.board_tiles = board_tiles
        self.my_tiles = my_tiles
        self.all_tiles = []
    
    def get_all_tiles(self):
        for run_set in self.board_tiles:
            for tile in run_set:
                self.all_tiles.append(tile)

        self.all_tiles += self.my_tiles

        return self.all_tiles
    
    def get_possible_actions(self, all_tiles):
        possible_runs = runs.get_possible_runs(all_tiles)
        possible_sets = sets.get_possible_sets(all_tiles)

        possible_actions = possible_runs + possible_sets

        return possible_actions