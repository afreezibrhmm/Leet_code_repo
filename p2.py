import time

# 1. Setup the 4x4 Grid
# '.' = Empty, 'X' = Obstacle, 'D' = Dirt
grid = [
    ['.', '.', 'X'],
    ['.', 'D', '.'],
    ['.', '.', '.']
]

# 2. Setup Agent Starting Position and Direction
agent_row = 0
agent_col = 0
direction = "RIGHT"  # Can be "RIGHT" or "DOWN"

print("Starting Grid Layout:")
print(f"Row 0: {grid[0]}")
print(f"Row 1: {grid[1]}")
print(f"Row 2: {grid[2]}\n")

# 3. Run the Simulation Loop for 5 Steps
for step in range(1, 6):
    print(f"=== Step {step} ===")
    print(f"Agent is currently at position: ({agent_row}, {agent_col})")
    
    current_cell = grid[agent_row][agent_col]

    # RULE 1: If the cell is dirty, clean it
    if current_cell == "D":
        print("-> Decision: Cell is DIRTY! Action: CLEANING.")
        grid[agent_row][agent_col] = "." # Spot is now clean
        
    # RULE 2: If moving RIGHT, look ahead
    elif direction == "RIGHT":
        next_col = agent_col + 1
        
        # Is the next space a wall or an obstacle?
        if next_col >= 3 or grid[agent_row][next_col] == "X":
            print("-> Decision: OBSTACLE or WALL ahead! Action: CHANGING DIRECTION TO DOWN.")
            direction = "DOWN"
        else:
            print("-> Decision: Path clear. Action: MOVING RIGHT.")
            agent_col = next_col

    # RULE 3: If moving DOWN, look ahead
    elif direction == "DOWN":
        next_row = agent_row + 1
        
        # Is the next space a floor boundary?
        if next_row >= 3 or grid[next_row][agent_col] == "X":
            print("-> Decision: OBSTACLE or WALL below! Action: CHANGING DIRECTION TO RIGHT.")
            direction = "RIGHT"
        else:
            print("-> Decision: Path clear. Action: MOVING DOWN.")
            agent_row = next_row

    print(f"Updated Grid State:")
    print(f"Row 0: {grid[0]}")
    print(f"Row 1: {grid[1]}")
    print(f"Row 2: {grid[2]}\n")
    time.sleep(1) # Pause for 1 second so you can read the output