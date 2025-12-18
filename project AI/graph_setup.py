import networkx as nx

def get_graph():
    """
    Creates and returns a complex Directed Graph (Tree structure) for detailed visualization.
    Structure: Strict Tree (No crossing edges).
    Root(S) -> 3 Branches (L, M, R) -> Sub-branches -> Leaves.
    """
    G = nx.DiGraph()
    
    # ---------------------------------------------------------
    # 1. Define Edges (u, v, weight)
    # ---------------------------------------------------------
    edges = [
        # Level 0 -> 1
        ('S', 'L1', 3), ('S', 'M1', 4), ('S', 'R1', 5), # M1 looks cheapest
        
        # Branch L (Left) - Dead End Branch
        ('L1', 'L2a', 2), ('L1', 'L2b', 5),
        ('L2a', 'L3a', 3), ('L2a', 'L3b', 4),
        ('L2b', 'L3c', 2),
        ('L3b', 'L4', 5), # Deep dead end
        
        # Branch M (Middle) - False Lead (Trap)
        ('M1', 'M2a', 2), ('M1', 'M2b', 1), # M2b looks very good
        ('M2a', 'M3a', 3), 
        ('M2b', 'M3b', 2), # Dead end
        
        # Branch R (Right) - The Solution Path
        ('R1', 'R2a', 3), ('R1', 'R2b', 2),
        ('R2a', 'R3a', 4), ('R2b', 'R3b', 2),
        ('R3b', 'Goal', 1) 
    ]
    
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
        
    # ---------------------------------------------------------
    # 2. Define Positions (Strict Hierarchical Tree Layout)
    # ---------------------------------------------------------
    # S at (0, 8)
    
    pos = {
        'S': (0, 8),
        
        # Level 1 (Spread wide)
        'L1': (-6, 6),
        'M1': (0, 6),
        'R1': (6, 6),
        
        # Level 2 (Sub-branches)
        'L2a': (-8, 4), 'L2b': (-5, 4),
        'M2a': (-1, 4), 'M2b': (1, 4),
        'R2a': (5, 4),  'R2b': (8, 4),
        
        # Level 3
        'L3a': (-9, 2), 'L3b': (-7, 2), 'L3c': (-5, 2),
        'M3a': (-2, 2), 'M3b': (1, 2),
        'R3a': (6, 2),  'R3b': (8, 2),
        
        # Level 4
        'L4': (-7, 0),
        'Goal': (8, 0) # Goal directly below R3b
    }
    
    # ---------------------------------------------------------
    # 3. Define Heuristics (Manhattan to Goal at 8,0)
    # ---------------------------------------------------------
    # Goal is at (8, 0).
    # H values should encourage exploring M first (heuristic trap), then L or R?
    # True distance is large for L and M (since no path exists, but h can be finite).
    
    heuristics = {
        'S': 8,
        
        'L1': 14, # Far
        'M1': 5,  # Looks good (Optimistic trap)
        'R1': 6,  # Actual path
        
        'L2a': 14, 'L2b': 12,
        'M2a': 7,  'M2b': 2, # Looks VERY good
        'R2a': 5,  'R2b': 3,
        
        'L3a': 99, 'L3b': 14, 'L3c': 99,
        'M3a': 99, 'M3b': 1, # Looks like almost there
        'R3a': 99, 'R3b': 1, # Almost there (True)
        
        'L4': 99,
        'Goal': 0
    }
    
    return G, pos, heuristics
