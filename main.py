import os
import copy

def display_grid(grid):
    os.system('cls' if os.name == 'nt' else 'clear')
    rows = len(grid)
    cols = len(grid[0])
    
    print("    " + "   ".join(map(str, range(cols))))
    print("  +" + "---+" * cols)
    
    for r in range(rows):
        row_str = "|".join([cell.center(3) for cell in grid[r]])
        print(f"{r} |{row_str}|")
        print("  +" + "---+" * cols)

def check_win(grid, endpoints):
    if any(cell == " " for row in grid for cell in row):
        return False
        
    for char in set(endpoints.values()):
        char_cells = [(r, c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c] == char]
        
        start_node = [p for p, c in endpoints.items() if c == char][0]
        end_node = [p for p, c in endpoints.items() if c == char][1]
        
        visited = set()
        stack = [start_node]
        
        while stack:
            curr = stack.pop()
            if curr not in visited:
                visited.add(curr)
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = curr[0] + dr, curr[1] + dc
                    if (nr, nc) in char_cells and (nr, nc) not in visited:
                        stack.append((nr, nc))
                        
        if len(visited) != len(char_cells):
            return False
            
        if end_node not in visited:
            return False
            
    return True

height, width = 5, 5
grid = [[" " for _ in range(width)] for _ in range(height)]

endpoints = {
    (0, 0): "b", (4, 3): "b",
    (0, 3): "p", (3, 1): "p",
    (1, 2): "y", (3, 3): "y",
    (0, 4): "g", (4, 4): "g"
}

for (r, c), char in endpoints.items():
    grid[r][c] = char

moves = {"u": (-1, 0), "d": (1, 0), "l": (0, -1), "r": (0, 1)}
history = []

print("Character Matching Game!")
print("Format: 'row,col dir' (e.g., '(0,0) r').")
print("Commands: 'undo', 'reset', 'exit'.")
input("Press Enter to start...")

while True:
    display_grid(grid)
    
    if check_win(grid, endpoints):
        print("\nCONGRATULATIONS! You filled the grid and perfectly connected all characters!")
        break

    inp = input("\nYour move: ").lower().strip()
    
    if inp == "exit": 
        break
        
    if inp == "reset":
        grid = [[" " for _ in range(width)] for _ in range(height)]
        for (r, c), char in endpoints.items(): 
            grid[r][c] = char
        history.clear()
        continue
        
    if inp == "undo":
        if history:
            grid = history.pop()
        else:
            print("Nothing to undo!")
            input("Press Enter to continue...")
        continue

    try:
        pos_part, direction = inp.split()
        r_start, c_start = map(int, pos_part.strip("()").split(","))
        dr, dc = moves[direction]
        r_end, c_end = r_start + dr, c_start + dc
    except:
        print("Invalid format! Use 'row,col dir' like: 0,0 d")
        input("Press Enter to continue...")
        continue

    if not (0 <= r_end < height and 0 <= c_end < width):
        print("Move is out of bounds!")
        input("Press Enter to continue...")
        continue
    
    char = grid[r_start][c_start]
    if char == " ":
        print("There is no character at that position to move!")
        input("Press Enter to continue...")
        continue

    target_cell = grid[r_end][c_end]
    if target_cell != " ":
        if (r_end, c_end) in endpoints and endpoints[(r_end, c_end)] == char:
            pass 
        else:
            print("You cannot overwrite an existing path or a different endpoint!")
            input("Press Enter to continue...")
            continue

    history.append(copy.deepcopy(grid))

    grid[r_end][c_end] = char

print("Thank you for playing!")