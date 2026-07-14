import random
import time

class SimpleReflexAgent:
    def __init__(self, start_pos, start_dir):
        self.pos = start_pos  # (row, col)
        self.dir = start_dir  # 'N', 'E', 'S', 'W'
        
        # Mapping directions to grid coordinate changes (row, col)
        self.dir_moves = {'N': (-1, 0), 'E': (0, 1), 'S': (1, 0), 'W': (0, -1)}
        # Right turn sequence
        self.turn_right = {'N': 'E', 'E': 'S', 'S': 'W', 'W': 'N'}

    def perceive_and_act(self, grid):
        row, col = self.pos
        current_cell_status = grid[row][col]

        # Rule 1: If current location is dirty, clean it
        if current_cell_status == "D":
            print(f"Agent at {self.pos}: Cell is DIRTY. Action: CLEAN.")
            grid[row][col] = "." # Cell is now clean
            return

        # Calculate next position based on current direction
        d_row, d_col = self.dir_moves[self.dir]
        next_row, next_col = row + d_row, col + d_col

        # Rule 2: Check for boundaries or obstacles ahead
        grid_rows = len(grid)
        grid_cols = len(grid[0])
        
        is_wall = not (0 <= next_row < grid_rows and 0 <= next_col < grid_cols)
        is_obstacle = not is_wall and grid[next_row][next_col] == "X"

        if is_wall or is_obstacle:
            old_dir = self.dir
            self.dir = self.turn_right[self.dir]
            print(f"Agent at {self.pos} facing {old_dir}: OBSTACLE/WALL ahead. Action: TURN RIGHT to {self.dir}.")
        
        # Rule 3: Path is clear, move forward
        else:
            self.pos = (next_row, next_col)
            print(f"Agent action: MOVE FORWARD to {self.pos} facing {self.dir}.")

environment_grid = [
    ['.', '.', 'X', '.'],
    ['.', 'D', '.', '.'],
    ['X', '.', 'D', '.'],
    ['.', '.', '.', '.']
]

agent = SimpleReflexAgent(start_pos=(0, 0), start_dir='E')

def display_grid(grid, agent_pos):
    for r in range(len(grid)):
        row_str = ""
        for c in range(len(grid[0])):
            if (r, c) == agent_pos:
                row_str += "A "  # Agent Position
            else:
                row_str += f"{grid[r][c]} "
        print(row_str)
    print("-" * 15)

# Run simulation for 8 steps
print("Initial Grid Layout (A=Agent, X=Obstacle, D=Dirty, .=Empty):\n")
display_grid(environment_grid, agent.pos)

for step in range(1, 9):
    print(f"--- Step {step} ---")
    agent.perceive_and_act(environment_grid)
    display_grid(environment_grid, agent.pos)
    time.sleep(0.5)