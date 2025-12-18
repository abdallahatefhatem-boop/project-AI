def get_explanations():
    return {
        "DFS": """
Depth First Search (DFS)
-------------------------
Core Idea: Explore as deep as possible along each branch before backtracking.
Strategy: LIFO (Last In, First Out). It dives down a path until it hits a dead end or the goal.
Data Structure: Stack.
Optimal: NO. DFS does not guarantee the shortest path. It returns the first path it finds.
        """,
        "BFS": """
Breadth First Search (BFS)
---------------------------
Core Idea: Explore all neighbor nodes at the present depth prior to moving on to the nodes at the next depth level.
Strategy: FIFO (First In, First Out). It searches layer by layer.
Data Structure: Queue.
Optimal: YES (for unweighted graphs). It guarantees the shortest path in terms of number of edges.
        """,
        "UCS": """
Uniform Cost Search (UCS)
--------------------------
Core Idea: Expand the node with the lowest path cost g(n) from the start node.
Strategy: Best-first search based on path cost.
Data Structure: Priority Queue.
Optimal: YES. It guarantees the cheapest path in weighted graphs (assuming non-negative weights).
        """,
        "AStar": """
A* Search (A-Star)
-------------------
Core Idea: Expand the node with the lowest estimated total cost f(n) = g(n) + h(n).
   - g(n): Cost from start to node n.
   - h(n): Heuristic estimated cost from node n to goal.
Strategy: Best-first search using heuristic.
Data Structure: Priority Queue.
Optimal: YES (if heuristic is admissible, i.e., never overestimates).
        """
    }

def get_comparison_table():
    return """
Comparison Table
====================================================================================================
| Algorithm | Data Structure   | Strategy                | Optimal? | Uses Weights? | Best Use Case          |
|-----------|------------------|-------------------------|----------|---------------|------------------------|
| DFS       | Stack            | Deepest Node First      | No       | No            | Maze solving, specific |
|           |                  |                         |          |               | path constraints.      |
| BFS       | Queue            | Shallowest Node First   | Yes*     | No            | Shortest path in       |
|           |                  |                         |          |               | unweighted graphs.     |
| UCS       | Priority Queue   | Lowest Cost First       | Yes      | Yes           | Cheapest path in       |
|           |                  |                         |          |               | weighted graphs.       |
| A*        | Priority Queue   | Lowest f(n)=g(n)+h(n)   | Yes**    | Yes           | Efficient pathfinding  |
|           |                  |                         |          |               | in maps/games.         |
====================================================================================================
* BFS is optimal for number of edges.
** A* is optimal if h(n) is admissible.
"""

def get_conclusion():
    return """
Conclusion
==========
- Use BFS for unweighted graphs to find the shortest path (fewest steps).
- Use DFS if memory is limited or you need to search deeply/exhaustively (e.g., puzzles).
- Use UCS for weighted graphs to find the cheapest path, but it can be slow as it explores blindly.
- Use A* for weighted graphs when you have a heuristic (like distance to goal) to guide the search. 
  A* is generally the most efficient for pathfinding problems like navigation.
"""
