# game.py – main driver file
# Imports logic functions from game_logic.py
# and runs the game loop with a given agent.

import game_logic
import numpy as np
import random


# Check whether the board is monotonic
# (tiles are consistently increasing/decreasing
# along a row or column starting from a corner)
def check_monotonic(mat):
    np_mat = np.asarray(mat)
    max_index = np.argmax(np_mat)  # Index of largest tile in the grid

    # Identify which corner contains the maximum tile
    if max_index == 0:  # Top-left corner
        row_vector = np_mat[0, :]     # Entire top row
        column_vector = np_mat[:, 0]  # Entire left column
    elif max_index == 12:  # Bottom-left corner
        row_vector = np_mat[-1, :]    # Bottom row
        column_vector = np_mat[:, 0]  # Left column
    elif max_index == 3:  # Top-right corner
        row_vector = np_mat[0, :]     # Top row
        column_vector = np_mat[:, -1] # Right column
    elif max_index == 15:  # Bottom-right corner
        row_vector = np_mat[-1, :]    # Bottom row
        column_vector = np_mat[:, -1] # Right column
    else:
        return False  # Max tile not in a corner → not monotonic

    # Check monotonicity for row
    row_increasing = np.all(row_vector[1:] >= row_vector[:-1])
    row_decreasing = np.all(row_vector[1:] < row_vector[:-1])

    # Check monotonicity for column
    column_increasing = np.all(column_vector[1:] >= column_vector[:-1])
    column_decreasing = np.all(column_vector[1:] < column_vector[:-1])

    return row_decreasing or row_increasing or column_decreasing or column_increasing


# Main driver function
def play(agent):
    # Initialize the board
    mat = game_logic.start_game()
    game_over = False
    score = 0

    # Main game loop
    while not game_over:
        # Agent suggests list of moves (ordered by priority)
        op_list = agent.run(mat)
        changed = False
        counter = 0

        # Try moves until one is valid (max 4 attempts)
        while not changed and counter <= 3:
            x = op_list[counter][1]

            # Perform move according to agent’s decision
            if x == 0:        # Up
                mat, changed = game_logic.move_up(mat)
            elif x == 1:      # Down
                mat, changed = game_logic.move_down(mat)
            elif x == 2:      # Left
                mat, changed = game_logic.move_left(mat)
            elif x == 3:      # Right
                mat, changed = game_logic.move_right(mat)

            counter += 1

        # --- Optional scoring system (commented out) ---
        """
        max_index = np.argmax(mat)

        # Penalize if max tile not in a corner
        if not (max_index == 0 or max_index == 12 or max_index == 3 or max_index == 15):
            score -= 10

        # Reward if grid is monotonic
        res = check_monotonic(mat)
        if res is True:
            score += 20
        """

        # Check game status
        status = game_logic.get_current_state(mat)
        if status == 'GAME NOT OVER':
            # Randomly add a new 2 (90%) or 4 (10%)
            r = random.randint(1, 10)
            if r < 9:
                game_logic.add_new_2(mat)
            else:
                game_logic.add_new_4(mat)
        else:
            game_over = True  # Stop loop if game ended

    # Return fitness score for the agent:
    # (Max tile * 5) + strategy score
    return np.amax(mat) * 5 + score, np.amax(mat)
    # Alternative scoring:
    # return np.amax(mat) + score, np.amax(mat)
