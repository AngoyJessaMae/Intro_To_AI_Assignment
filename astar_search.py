import heapq
from typing import List, Tuple, Optional, Set

class Node:
    def __init__(self, x: int, y: int, g_cost: float = 0, h_cost: float = 0, parent: Optional['Node'] = None):
        self.x = x
        self.y = y
        self.g_cost = g_cost  # Cost from start to this node
        self.h_cost = h_cost  # Heuristic cost from this node to goal
        self.parent = parent
    
    def f_cost(self) -> float:
        return self.g_cost + self.h_cost
    
    def __lt__(self, other: 'Node') -> bool:
        return self.f_cost() < other.f_cost()
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Node):
            return False
        return self.x == other.x and self.y == other.y
    
    def __hash__(self) -> int:
        return hash((self.x, self.y))

def manhattan_distance(node1: Tuple[int, int], node2: Tuple[int, int]) -> float:
    """Calculate Manhattan distance between two points."""
    return abs(node1[0] - node2[0]) + abs(node1[1] - node2[1])

def get_neighbors(grid: List[List[str]], node: Node) -> List[Tuple[int, int]]:
    """Get valid neighboring cells (up, down, left, right)."""
    rows, cols = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    neighbors = []
    
    for dx, dy in directions:
        new_x, new_y = node.x + dx, node.y + dy
        if (0 <= new_x < rows and 0 <= new_y < cols and 
            grid[new_x][new_y] != '#'):  # Not an obstacle
            neighbors.append((new_x, new_y))
    
    return neighbors

def find_start_goal(grid: List[List[str]]) -> Tuple[Optional[Tuple[int, int]], Optional[Tuple[int, int]]]:
    """Find start (S) and goal (G) positions in the grid."""
    start = None
    goal = None
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 'S':
                start = (i, j)
            elif grid[i][j] == 'G':
                goal = (i, j)
    
    return start, goal

def astar_search(grid: List[List[str]]) -> Tuple[Optional[List[Tuple[int, int]]], float]:
    """Implement A* search algorithm."""
    start, goal = find_start_goal(grid)
    
    if not start or not goal:
        return None, 0.0
    
    open_set = []
    closed_set: Set[Tuple[int, int]] = set()
    
    start_node = Node(start[0], start[1], 0, manhattan_distance(start, goal))
    heapq.heappush(open_set, start_node)
    
    while open_set:
        current = heapq.heappop(open_set)
        
        if (current.x, current.y) == goal:
            # Reconstruct path
            path = []
            while current:
                path.append((current.x, current.y))
                current = current.parent
            return path[::-1], current.g_cost if current else 0.0
        
        closed_set.add((current.x, current.y))
        
        # Explore neighbors
        for neighbor_x, neighbor_y in get_neighbors(grid, current):
            if (neighbor_x, neighbor_y) in closed_set:
                continue
            
            tentative_g = current.g_cost + 1  # Assuming uniform cost of 1
            
            # Check if this path is better
            neighbor_node = Node(neighbor_x, neighbor_y, tentative_g, 
                               manhattan_distance((neighbor_x, neighbor_y), goal), current)
            
            # Check if this node is already in open_set with better cost
            should_add = True
            for open_node in open_set:
                if (open_node.x == neighbor_x and open_node.y == neighbor_y and 
                    open_node.g_cost <= tentative_g):
                    should_add = False
                    break
            
            if should_add:
                heapq.heappush(open_set, neighbor_node)
    
    return None, 0.0

def print_grid(grid: List[List[str]], path: Optional[List[Tuple[int, int]]] = None):
    """Print the grid with optional path visualization."""
    if path:
        # Create a copy of the grid to avoid modifying original
        display_grid = [row[:] for row in grid]
        
        # Mark path with '*' except start and goal
        for i, (x, y) in enumerate(path):
            if display_grid[x][y] not in ['S', 'G']:
                display_grid[x][y] = '*'
    else:
        display_grid = grid
    
    print("Grid:")
    for row in display_grid:
        print(' '.join(row))
    print()

def run_astar_example(grid: List[List[str]], example_name: str):
    """Run A* search on a grid example."""
    print(f"=== {example_name} ===")
    
    # Print original grid
    print_grid(grid)
    
    # Run A* search
    path, cost = astar_search(grid)
    
    if path:
        print(f"Shortest path found!")
        print(f"Path: {path}")
        print(f"Total path cost: {cost}")
        
        # Print grid with path
        print_grid(grid, path)
        
        # Print path coordinates
        print("Path coordinates:")
        for i, (x, y) in enumerate(path):
            print(f"Step {i}: ({x}, {y})")
    else:
        print("No path found!")
    
    print("-" * 50)

def main():
    """Main function with two example test cases."""
    
    # Example 1: Robot Navigation in a Warehouse Grid
    # Legend: S = Start (robot), G = Goal (delivery point), # = Shelf/Obstacle, . = Open aisle
    grid1 = [
        ['S', '.', '#', '#', '.', '.', '.', '#'],
        ['.', '.', '.', '#', '.', '#', '.', '.'],
        ['#', '#', '.', '.', '.', '#', '.', '#'],
        ['.', '.', '.', '#', '.', '.', '.', '.'],
        ['.', '#', '.', '#', '.', '#', '#', '.'],
        ['.', '#', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '#', '#', '.', '#', '.', 'G']
    ]
    
    # Example 2: Map Navigation (City Street Grid)
    # Legend: S = Start location, G = Destination, # = Building/Blocked road, . = Open road
    grid2 = [
        ['S', '.', '.', '#', '.', '.', '.', '.', '#', '.'],
        ['.', '#', '.', '#', '.', '#', '#', '.', '.', '.'],
        ['.', '#', '.', '.', '.', '.', '#', '.', '#', '.'],
        ['.', '.', '#', '#', '#', '.', '.', '.', '#', '.'],
        ['#', '.', '.', '.', '#', '.', '#', '.', '.', '.'],
        ['.', '.', '#', '.', '.', '.', '#', '.', '#', '.'],
        ['.', '#', '#', '.', '#', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '#', '.', '#', '#', '.', 'G']
    ]
    
    print("A* Search Algorithm")
    print("=" * 50)
    print("Choose an example to run:")
    print("  1 - Robot Navigation in a Warehouse Grid")
    print("  2 - Map Navigation (City Street Grid)")
    print("=" * 50)
    
    choice = input("Enter your choice (1 or 2): ").strip()
    print()
    
    if choice == '1':
        run_astar_example(grid1, "Example 1: Robot Navigation in a Warehouse Grid")
    elif choice == '2':
        run_astar_example(grid2, "Example 2: Map Navigation (City Street Grid)")
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()