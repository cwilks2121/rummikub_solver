import ast
import gameState
import mcts

current_board = []
with open("current_board.txt", "r") as f:
    for line in f.readlines():
        line = line.strip()
        line = ast.literal_eval(line)
        current_board.append(line)

current_hand = []
with open("current_hand.txt", "r") as f:
    for line in f.readlines():
        line = line.strip()
        line = ast.literal_eval(line)
        current_hand.append(line)

game_state = gameState.State(current_board, current_hand)
tiles = game_state.get_all_tiles()
possible_actions = game_state.get_possible_actions(tiles)

tree_search = mcts.MCTS(possible_actions, current_hand)
for first_action in possible_actions:
    board, hand = tree_search.run(first_action)

