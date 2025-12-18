import heapq
from collections import deque
import networkx as nx
import time

def calculate_path_cost(graph, path):
    """Auxiliary function to calculate the cost of a path."""
    if not path:
        return 0
    cost = 0
    for i in range(len(path) - 1):
        u, v = path[i], path[i+1]
        cost += graph[u][v].get('weight', 1)
    return cost

def dfs(graph, start, goal):
    """
    Depth First Search (DFS)
    """
    start_time = time.time()
    stack = [(start, [start])]
    visited = set()
    steps_log = []

    while stack:
        # Log Frontier: just nodes
        current_stack_nodes = [item[0] for item in stack]
        steps_log.append({'frontier': current_stack_nodes, 'visited': list(visited), 'current': None})

        (node, path) = stack.pop()
        
        steps_log[-1]['current'] = node

        if node not in visited:
            visited.add(node)

            if node == goal:
                end_time = time.time()
                cost = calculate_path_cost(graph, path)
                return path, list(visited), cost, steps_log, end_time - start_time

            # Reverse sort for alphabetical consistency in stack pop if nodes are strings, 
            # otherwise just generic iteration. 
            # We handle potential non-sortable nodes (like tuples in maze) by converting to list.
            neighbors = list(graph.neighbors(node))
            try:
                neighbors.sort(reverse=True)
            except:
                pass # If nodes are not comparable, just skip sorting or sort by str representation
            
            for neighbor in neighbors:
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    end_time = time.time()
    return None, list(visited), 0, steps_log, end_time - start_time

def bfs(graph, start, goal):
    """
    Breadth First Search (BFS)
    """
    start_time = time.time()
    queue = deque([(start, [start])])
    visited = set()
    steps_log = []

    while queue:
        # Log Frontier: just nodes
        current_queue_nodes = [item[0] for item in queue]
        steps_log.append({'frontier': current_queue_nodes, 'visited': list(visited), 'current': None})

        (node, path) = queue.popleft()
        
        steps_log[-1]['current'] = node

        if node not in visited:
            visited.add(node)

            if node == goal:
                end_time = time.time()
                cost = calculate_path_cost(graph, path)
                return path, list(visited), cost, steps_log, end_time - start_time

            neighbors = list(graph.neighbors(node))
            try:
                neighbors.sort()
            except:
                pass

            for neighbor in neighbors:
                if neighbor not in visited:
                     # Check if not in queue to avoid duplicates
                     if neighbor not in [x[0] for x in queue]:
                        queue.append((neighbor, path + [neighbor]))
    
    end_time = time.time()
    return None, list(visited), 0, steps_log, end_time - start_time

def ucs(graph, start, goal):
    """
    Uniform Cost Search (UCS)
    """
    start_time = time.time()
    # Priority Queue stores (cost, current_node, path)
    # Note: for complex node types (tuples), python heap comparison might fail if costs are equal.
    # We add a tie-breaker counter or ensure nodes are comparable.
    # Here we assume nodes are comparable or unique enough.
    pq = [(0, start, [start])]
    visited = set()
    steps_log = []

    while pq:
        # Log Frontier: just nodes from (cost, node, path)
        current_pq_nodes = [item[1] for item in pq]
        steps_log.append({'frontier': current_pq_nodes, 'visited': list(visited), 'current': None})

        (cost, node, path) = heapq.heappop(pq)
        
        steps_log[-1]['current'] = node

        if node not in visited:
            visited.add(node)

            if node == goal:
                 end_time = time.time()
                 return path, list(visited), cost, steps_log, end_time - start_time

            neighbors = graph.neighbors(node)
            for neighbor in neighbors:
                if neighbor not in visited:
                    edge_weight = graph[node][neighbor].get('weight', 1)
                    new_cost = cost + edge_weight
                    heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))
    
    end_time = time.time()
    return None, list(visited), 0, steps_log, end_time - start_time

def a_star(graph, start, goal, heuristics):
    """
    A* Search
    """
    start_time = time.time()
    # Priority Queue stores (f, g, current_node, path)
    h_start = heuristics(start, goal) if callable(heuristics) else heuristics.get(start, 0)
    
    pq = [(h_start, 0, start, [start])]
    visited = set()
    steps_log = []

    while pq:
        # Log Frontier: just nodes from (f, g, node, path)
        current_pq_nodes = [item[2] for item in pq]
        steps_log.append({'frontier': current_pq_nodes, 'visited': list(visited), 'current': None})

        (f, g, node, path) = heapq.heappop(pq)
        
        steps_log[-1]['current'] = node

        if node not in visited:
            visited.add(node)

            if node == goal:
                 end_time = time.time()
                 return path, list(visited), g, steps_log, end_time - start_time

            neighbors = graph.neighbors(node)
            for neighbor in neighbors:
                if neighbor not in visited:
                    edge_weight = graph[node][neighbor].get('weight', 1)
                    new_g = g + edge_weight
                    
                    # Handle heuristic being a function or a dict
                    h_val = 0
                    if callable(heuristics):
                        h_val = heuristics(neighbor, goal)
                    else:
                        h_val = heuristics.get(neighbor, 0)
                        
                    new_f = new_g + h_val
                    heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))
    
    end_time = time.time()
    return None, list(visited), 0, steps_log, end_time - start_time
