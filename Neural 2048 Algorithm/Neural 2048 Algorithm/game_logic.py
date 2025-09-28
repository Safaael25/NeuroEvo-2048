# logic.py – contains all the core game logic
# This file is imported in game.py (main file)

import random  # used for generating random numbers


# Initialize a new game (4x4 grid)
def start_game():
    # Create a 4x4 matrix filled with zeros
    mat = []
    for i in range(4):
        mat.append([0] * 4)

    # Add an initial '2' in a random empty cell
    add_new_2(mat)
    return mat


# Add a new '2' in a random empty cell
def add_new_2(mat):
    # Pick a random row and column
    r = random.randint(0, 3)
    c = random.randint(0, 3)

    # Keep searching until an empty cell is found
    while mat[r][c] != 0:
        r = random.randint(0, 3)
        c = random.randint(0, 3)

    # Place the value 2 in the chosen cell
    mat[r][c] = 2


# Add a new '4' in a random empty cell
def add_new_4(mat):
    r = random.randint(0, 3)
    c = random.randint(0, 3)

    while mat[r][c] != 0:
        r = random.randint(0, 3)
        c = random.randint(0, 3)

    mat[r][c] = 4


# Check the current state of the game
def get_current_state(mat):
    # If any cell has 2048 → the player wins
    for i in range(4):
        for j in range(4):
            if mat[i][j] == 2048:
                return 'WON'

    # If there is at least one empty cell → game continues
    for i in range(4):
        for j in range(4):
            if mat[i][j] == 0:
                return 'GAME NOT OVER'

    # Check if any possible merge exists
    for i in range(3):
        for j in range(3):
            if mat[i][j] == mat[i + 1][j] or mat[i][j] == mat[i][j + 1]:
                return 'GAME NOT OVER'

    for j in range(3):
        if mat[3][j] == mat[3][j + 1]:
            return 'GAME NOT OVER'

    for i in range(3):
        if mat[i][3] == mat[i + 1][3]:
            return 'GAME NOT OVER'

    # No moves left → player loses
    return 'LOST'


# --- Grid transformation functions ---

# Compress the grid (slide numbers left, remove gaps)
def compress(mat):
    changed = False  # Track if any changes happened
    new_mat = [[0] * 4 for _ in range(4)]  # Empty 4x4 grid

    for i in range(4):
        pos = 0  # Position to place next non-zero value
        for j in range(4):
            if mat[i][j] != 0:
                new_mat[i][pos] = mat[i][j]
                if j != pos:  # A shift happened
                    changed = True
                pos += 1

    return new_mat, changed


# Merge adjacent equal cells in a row
def merge(mat):
    changed = False

    for i in range(4):
        for j in range(3):
            if mat[i][j] == mat[i][j + 1] and mat[i][j] != 0:
                mat[i][j] *= 2  # Double the value
                mat[i][j + 1] = 0  # Clear merged cell
                changed = True

    return mat, changed


# Reverse each row (mirror horizontally)
def reverse(mat):
    new_mat = []
    for i in range(4):
        new_mat.append([])
        for j in range(4):
            new_mat[i].append(mat[i][3 - j])
    return new_mat


# Transpose the grid (swap rows and columns)
def transpose(mat):
    new_mat = []
    for i in range(4):
        new_mat.append([])
        for j in range(4):
            new_mat[i].append(mat[j][i])
    return new_mat


# --- Move operations ---

# Move left
def move_left(grid):
    new_grid, changed1 = compress(grid)      # Step 1: slide left
    new_grid, changed2 = merge(new_grid)     # Step 2: merge
    changed = changed1 or changed2
    new_grid, _ = compress(new_grid)         # Step 3: slide again
    return new_grid, changed


# Move right
def move_right(grid):
    new_grid = reverse(grid)                 # Mirror → act like left
    new_grid, changed = move_left(new_grid)  # Apply left move
    new_grid = reverse(new_grid)             # Reverse back
    return new_grid, changed


# Move up
def move_up(grid):
    new_grid = transpose(grid)               # Rotate grid
    new_grid, changed = move_left(new_grid)  # Apply left move
    new_grid = transpose(new_grid)           # Rotate back
    return new_grid, changed


# Move down
def move_down(grid):
    new_grid = transpose(grid)               # Rotate grid
    new_grid, changed = move_right(new_grid) # Apply right move
    new_grid = transpose(new_grid)           # Rotate back
    return new_grid, changed


# This file only contains the core logic functions
# They are imported and used in game.py (the main file)
