import random

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    # If no history, start with random
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # Counter dictionary
    counter = {"R": "P", "P": "S", "S": "R"}

    # --- Strategy 1: Counter Most Frequent Move ---
    most_common = max(set(opponent_history), key=opponent_history.count)
    frequent_counter = counter[most_common]

    # --- Strategy 2: Pattern Detection (Last 3 moves) ---
    last_three = "".join(opponent_history[-3:])
    pattern_counts = {}

    for i in range(len(opponent_history) - 3):
        pattern = "".join(opponent_history[i:i+3])
        next_move = opponent_history[i+3]
        if pattern == last_three:
            if next_move in pattern_counts:
                pattern_counts[next_move] += 1
            else:
                pattern_counts[next_move] = 1

    if pattern_counts:
        predicted = max(pattern_counts, key=pattern_counts.get)
        return counter[predicted]

    # Fallback strategy
    return frequent_counter