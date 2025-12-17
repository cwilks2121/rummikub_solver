from collections import defaultdict

def get_possible_sets(tiles):
    possible_sets = []
    wilds = [t for t in tiles if t == (0, 'W')]
    tiles = [t for t in tiles if t != (0, 'W')]

    by_num = defaultdict(list)

    for number, color in tiles:
        by_num[number].append(color)
    
    for num, colors in by_num.items():
        if len(colors) < 3:
            continue

        unique_colors = list(set(colors))
        if len(unique_colors) < 3:
            continue
        
        cur_set = []
        for color in unique_colors:
            cur_set.append((num, color))
        
        possible_sets.append(cur_set)

    return possible_sets
