from src.maps.level1 import LEVEL_1
from src.maps.level2 import LEVEL_2

def check_map(name, data):
    print(f"Checking {name}...")
    rows = len(data)
    cols = len(data[0])
    
    # Check rectangularity
    for i, row in enumerate(data):
        if len(row) != cols:
            print(f"ERROR: Row {i} has length {len(row)}, expected {cols}")
            return

    # Check boundaries
    if data[0] != '.' * cols:
        print("ERROR: Top row is not all walls")
    if data[-1] != '.' * cols:
        print("ERROR: Bottom row is not all walls")
    
    for i, row in enumerate(data):
        if row[0] != '.':
            print(f"ERROR: Row {i} does not start with wall")
        if row[-1] != '.':
            print(f"ERROR: Row {i} does not end with wall")

    # Check entities
    entities = ['P', 'E', 'T', 'D']
    for r, row in enumerate(data):
        for c, tile in enumerate(row):
            if tile in entities:
                # Check if on boundary (should be impossible if boundaries are walls)
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                    print(f"ERROR: Entity {tile} at ({c}, {r}) is on the boundary!")
                
                # Check neighbors (optional, but good to know if stuck)
                # walls = 0
                # if data[r-1][c] == '.': walls += 1
                # if data[r+1][c] == '.': walls += 1
                # if data[r][c-1] == '.': walls += 1
                # if data[r][c+1] == '.': walls += 1
                # if walls == 4:
                #     print(f"WARNING: Entity {tile} at ({c}, {r}) is completely enclosed by walls")

    print(f"{name} check complete.")

check_map("LEVEL_1", LEVEL_1)
check_map("LEVEL_2", LEVEL_2)
