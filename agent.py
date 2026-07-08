# 1. Setup the 3x3 Grid
# '.' = Empty, 'X' = Obstacle, 'D' = Dirt
grid = [
    ['.', 'D', 'X'],
    ['D', 'D', '.'],
    ['.', '.', '.']
]

# 2. Agent Starting Position
agent_row = 0
agent_col = 0

print("--- WELCOME TO THE AGENT SIMULATOR ---")
print("Controls: 'w' (Up), 's' (Down), 'a' (Left), 'd' (Right), 'q' (Quit)\n")

# 3. Main Game Loop
while True:
    # Print the current grid layout with the agent 'A' visible
    print("Current Grid Layout:")
    for r in range(3):
        row_display = []
        for c in range(3):
            if r == agent_row and c == agent_col:
                row_display.append("A") # 'A' represents the Agent
            else:
                row_display.append(grid[r][c])
        print(f"Row {r}: {row_display}")
    
    # REFLEX RULE: Automatically clean if standing on Dirt
    if grid[agent_row][agent_col] == "D":
        print("\n[Reflex Action]: Cleaned dirt at this position!")
        grid[agent_row][agent_col] = "."

    # Get direction choice from the user
    move = input("\nYour move (w/a/s/d or q to quit): ").lower()

    if move == 'q':
        print("Goodbye!")
        break

    # Setup temporary next positions to test if the move is safe
    next_row = agent_row
    next_col = agent_col

    if move == 'w':    # Move Up
        next_row -= 1
    elif move == 's':  # Move Down
        next_row += 1
    elif move == 'a':  # Move Left
        next_col -= 1
    elif move == 'd':  # Move Right
        next_col += 1
    else:
        print("Invalid input! Use w, a, s, or d.")
        continue

    # REFLEX RULE: Check if the user's choice hits a wall or obstacle
    is_outside_grid = next_row < 0 or next_row >= 3 or next_col < 0 or next_col >= 3
    
    if is_outside_grid:
        print("❌ Action Blocked: You hit a wall!")
    elif grid[next_row][next_col] == "X":
        print("❌ Action Blocked: There is an obstacle (X) in the way!")
    else:
        # Path is clear, update the agent's actual position
        agent_row = next_row
        agent_col = next_col
    print("-" * 30)