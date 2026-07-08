import random

print("--- CUSTOM AGENT SIMULATOR CONFIGURATION ---")

# 1. Get Grid Size from User
size = int(input("Enter grid size (e.g., 3 for 3x3, 4 for 4x4): "))

# 2. Get Starting Coordinates
print(f"Choose a starting position from 0 to {size - 1}:")
agent_row = int(input(f"Enter starting ROW: "))
agent_col = int(input(f"Enter starting COLUMN: "))

# Ensure the user's starting coordinates are actually inside the grid
if agent_row >= size or agent_col >= size or agent_row < 0 or agent_col < 0:
    print("Invalid starting position! Defaulting to (0,0).")
    agent_row, agent_col = 0, 0

# 3. Dynamically Generate the Grid
# We fill it randomly with '.' (70%), 'D' (15%), and 'X' (15%)
grid_choices = ['D', '.', '.', 'D', 'D', '.', '.', 'D', 'X']
grid = []
for r in range(size):
    row_list = []
    for c in range(size):
        row_list.append(random.choice(grid_choices))
    grid.append(row_list)

# Make sure the agent's starting spot doesn't have an obstacle
grid[agent_row][agent_col] = '.'

print("\nGrid generation complete! Controls: 'w' (Up), 's' (Down), 'a' (Left), 'd' (Right), 'q' (Quit)\n")

# 4. Traversal Loop
while True:
    # Print the custom grid layout
    print("Current Grid Layout:")
    for r in range(size):
        row_display = []
        for c in range(size):
            if r == agent_row and c == agent_col:
                row_display.append("A")  # 'A' represents the Agent
            else:
                row_display.append(grid[r][c])
        print(f"Row {r}: {row_display}")
    
    # REFLEX RULE: Automatically clean if standing on Dirt
    if grid[agent_row][agent_col] == "D":
        print("\n[Reflex Action]: Cleaned dirt at this position!")
        grid[agent_row][agent_col] = "."

    # Get user direction
    move = input("\nYour move (w/a/s/d or q to quit): ").lower()

    if move == 'q':
        print("Goodbye!")
        break

    next_row, next_col = agent_row, agent_col

    if move == 'w':    next_row -= 1
    elif move == 's':  next_row += 1
    elif move == 'a':  next_col -= 1
    elif move == 'd':  next_col += 1
    else:
        print("Invalid input! Use w, a, s, or d.")
        continue

    # REFLEX RULE: Check bounds and obstacles based on the chosen size
    is_outside_grid = next_row < 0 or next_row >= size or next_col < 0 or next_col >= size
    
    if is_outside_grid:
        print("❌ Action Blocked: You hit a wall!")
    elif grid[next_row][next_col] == "X":
        print("❌ Action Blocked: There is an obstacle (X) in the way!")
    else:
        # Update agent position
        agent_row = next_row
        agent_col = next_col
    print("-" * 30)