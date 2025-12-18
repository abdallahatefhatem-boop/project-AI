import networkx as nx
import random
import math

# -----------------------------------------------------------------------------
# MAZE DOMAIN
# -----------------------------------------------------------------------------

def generate_maze(rows=10, cols=10):
    """
    Generates a random perfect maze using DFS and converts it to a NetworkX Graph.
    """
    # 1. Create a grid graph
    # We will use a grid where nodes are (r, c)
    # Initially, no edges exist (walls everywhere). We will add edges (carve paths).
    
    maze_graph = nx.Graph()
    for r in range(rows):
        for c in range(cols):
            maze_graph.add_node((r, c))
            
    # DFS Recursive Backtracker for Maze Generation
    stack = [(0, 0)]
    visited = set([(0, 0)])
    
    while stack:
        current = stack[-1]
        r, c = current
        
        # Get unvisited neighbors
        neighbors = []
        # Possible moves: Up, Down, Left, Right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                neighbors.append((nr, nc))
                
        if neighbors:
            next_node = random.choice(neighbors)
            visited.add(next_node)
            stack.append(next_node)
            
            # Remove wall (add edge) between current and next
            maze_graph.add_edge(current, next_node, weight=1)
        else:
            stack.pop()
            
    # Positions for visualization (flipped y for typical matrix view)
    pos = {n: (n[1], rows - n[0] - 1) for n in maze_graph.nodes()}
    
    return maze_graph, pos

def maze_heuristic(node, goal):
    """Manhattan distance heuristic for grid."""
    r1, c1 = node
    r2, c2 = goal
    return abs(r1 - r2) + abs(c1 - c2)


# -----------------------------------------------------------------------------
# KNIGHT'S TOUR / CHESS DOMAIN
# -----------------------------------------------------------------------------

def get_knight_moves(r, c, board_size):
    moves = [
        (r+2, c+1), (r+2, c-1), (r-2, c+1), (r-2, c-1),
        (r+1, c+2), (r+1, c-2), (r-1, c+2), (r-1, c-2)
    ]
    valid_moves = []
    for nr, nc in moves:
        if 0 <= nr < board_size and 0 <= nc < board_size:
            valid_moves.append((nr, nc))
    return valid_moves

def generate_knight_graph(board_size=8, obstacles=0.15):
    """
    Generates a graph representing valid Knight moves on a chess board.
    obstacles: percentage of nodes to block (remove).
    """
    G = nx.Graph()
    
    # 1. Create all nodes
    all_nodes = []
    for r in range(board_size):
        for c in range(board_size):
            all_nodes.append((r, c))
            
    # 2. Determine blocked nodes
    # Exclude start (0,0) and goal (last, last) from being blocked
    start = (0, 0)
    goal = (board_size-1, board_size-1)
    
    possible_obstacles = [n for n in all_nodes if n != start and n != goal]
    num_obstacles = int(len(possible_obstacles) * obstacles)
    blocked = set(random.sample(possible_obstacles, num_obstacles))
    
    for node in all_nodes:
        if node not in blocked:
            G.add_node(node)
            
    # 3. Add edges between unblocked nodes
    for u in G.nodes():
        r, c = u
        for v in get_knight_moves(r, c, board_size):
            if v in G.nodes(): # exists (not blocked)
                if not G.has_edge(u, v):
                    G.add_edge(u, v, weight=1)
                    
    # Positions: standard grid
    pos = {n: (n[1], board_size - n[0] - 1) for n in G.nodes()}
    
    return G, pos

def knight_heuristic(node, goal):
    """
    Heuristic for Knight's move.
    """
    r1, c1 = node
    r2, c2 = goal
    # Simple Euclidean / 2 roughly estimates moves
    val = math.sqrt((r1 - r2)**2 + (c1 - c2)**2)
    return val / 2.0 


# -----------------------------------------------------------------------------
# DOMAIN FACTORY
# -----------------------------------------------------------------------------

def get_domain(domain_name):
    """
    Returns (G, pos, heuristics_func, start_node, goal_node)
    """
    if domain_name == "Tree":
        import graph_setup
        G, pos, h_dict = graph_setup.get_graph()
        # Wrap dict in function
        def h_func(n, g): return h_dict.get(n, 0)
        return G, pos, h_func, 'S', 'Goal'
        
    elif domain_name == "Maze (10x10)":
        rows, cols = 10, 10
        G, pos = generate_maze(rows, cols)
        start = (0, 0)
        goal = (rows-1, cols-1)
        return G, pos, maze_heuristic, start, goal

    elif domain_name == "Maze (Large 20x20)":
        rows, cols = 20, 20
        G, pos = generate_maze(rows, cols)
        start = (0, 0)
        goal = (rows-1, cols-1)
        return G, pos, maze_heuristic, start, goal
        
    elif domain_name == "Knight's Path (8x8)":
        bs = 8
        G, pos = generate_knight_graph(bs, obstacles=0.20) # 20% obstacles
        start = (0, 0)
        goal = (bs-1, bs-1)
        return G, pos, knight_heuristic, start, goal
    
    else:
        # Default fallback
        import graph_setup
        G, pos, h_dict = graph_setup.get_graph()
        def h_func(n, g): return h_dict.get(n, 0)
        return G, pos, h_func, 'S', 'Goal'
