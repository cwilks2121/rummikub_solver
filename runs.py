from collections import defaultdict

def get_possible_runs(tiles):
    possible_runs = []
    wilds = [t for t in tiles if t == (0, 'W')]
    tiles = [t for t in tiles if t != (0, 'W')]

    by_color = defaultdict(list)

    for number, color in tiles:
        by_color[color].append(number)
    
    for color, nums in by_color.items():
        nums.sort()
        all_runs_non_color = _find_all_consecutive_subruns(nums)

        for run in all_runs_non_color:
            cur_run = []
            for num in run:
                cur_run.append((num, color))
            possible_runs.append(cur_run)

    return possible_runs

def _find_all_consecutive_subruns(nums):
    if len(nums) < 3:
        return []

    runs = []
    current = [nums[0]]

    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1] + 1:
            current.append(nums[i])
        else:
            runs.extend(_all_subruns(current))
            current = [nums[i]]

    runs.extend(_all_subruns(current))
    return runs

def _all_subruns(run):
    subruns = []
    n = len(run)

    if n < 3:
        return []

    for length in range(3, n + 1):
        for start in range(n - length + 1):
            subruns.append(run[start:start + length])

    return subruns