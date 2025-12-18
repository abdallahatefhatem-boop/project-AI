import networkx as nx
import matplotlib.pyplot as plt

# Default Theme (Light) - Fallback
DEFAULT_THEME = {
    'background': '#FFFFFF',
    'node_default': '#ECEFF1',
    'node_start': '#66BB6A',
    'node_goal': '#EF5350',
    'visited': '#FFF176',
    'frontier': '#42A5F5',
    'current': '#FFA726',
    'path': '#4CAF50',
    'edge_default': '#B0BEC5',
    'text': '#37474F',
    'edge_text': '#455A64'
}

def get_node_size(G):
    """
    Dynamically calculate node size based on graph size.
    """
    count = G.number_of_nodes()
    if count > 200:
        return 50
    elif count > 100:
        return 100
    elif count > 50:
        return 300
    else:
        return 1600

import numpy as np

def draw_graph_base(G, pos, ax, title, theme=None):
    """
    Draws the base graph with professional styling and theme support.
    Automatically detects grid/chess graphs to draw checkerboard.
    """
    if theme is None:
        theme = DEFAULT_THEME
        
    # Set background
    ax.set_facecolor(theme['background'])
    ax.figure.patch.set_facecolor(theme['background'])
    
    ax.set_title(title, fontsize=12, fontweight='bold', pad=10, color=theme['text'])
    
    # Grid/Chess Detection Heuristic
    # Check if nodes are tuples (r, c) and pos values are integers
    is_grid = False
    if len(G) > 0:
        sample_node = next(iter(G.nodes()))
        if isinstance(sample_node, tuple) and len(sample_node) == 2:
            is_grid = True
            
    if is_grid:
        # Determine bounds
        xs = [p[0] for p in pos.values()]
        ys = [p[1] for p in pos.values()]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        
        # Draw Checkerboard
        # Assuming compact grid from 0 to N
        width = int(max_x - min_x + 1)
        height = int(max_y - min_y + 1)
        
        # Only draw board if dimensions are reasonable (e.g., chess 8x8)
        if width <= 20 and height <= 20: 
            # Create checkerboard pattern
            board = np.zeros((height, width))
            # Make sure it aligns with typical chess board pattern
            board[1::2, ::2] = 1
            board[::2, 1::2] = 1
            
            # Use a subtle color scheme for the board
            # 0 = light square, 1 = dark square
            cmap = plt.cm.colors.ListedColormap(['#f0d9b5', '#b58863']) # Classic wood chess colors
            
            ax.imshow(board, cmap=cmap, origin='lower', 
                      extent=[min_x-0.5, max_x+0.5, min_y-0.5, max_y+0.5], zorder=0)

    
    node_size = get_node_size(G)
    width = 1 if G.number_of_nodes() > 50 else 2
    arrow_size = 10 if G.number_of_nodes() > 50 else 20
    
    # Check if directed
    is_directed = G.is_directed()
    
    # Draw Edges first
    # For grid, make edges simpler or invisible if path will be shown? 
    # Let's keep them but make them faint for grids
    edge_alpha = 0.3 if is_grid else 1.0
    
    nx.draw_networkx_edges(G, pos, ax=ax, width=width, edge_color=theme['edge_default'], 
                           arrows=is_directed, arrowsize=arrow_size, alpha=edge_alpha)
    
    # Draw Nodes
    # For chess, existing nodes are "squares". We draw them small on top of the board.
    node_color = theme['node_default']
    if is_grid:
        node_size = node_size * 0.6 # Smaller nodes on grid
        
    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=node_size, node_color=node_color, 
                           edgecolors=theme['text'], linewidths=1) # Use text color for node border
    
    # Draw Labels only if small graph
    if G.number_of_nodes() < 50:
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_family='sans-serif', font_weight='bold', font_color=theme['text'])
    
    ax.axis('off')

def draw_step(G, pos, ax, step_data, title, theme=None):
    """
    Draws a single step of the algorithm for animation.
    """
    if theme is None:
        theme = DEFAULT_THEME

    ax.clear()
    draw_graph_base(G, pos, ax, title, theme)
    
    frontier_nodes = step_data.get('frontier', [])
    visited_nodes = step_data.get('visited', [])
    current_node = step_data.get('current')
    
    node_size = get_node_size(G)
    
    # Draw Visited
    if visited_nodes:
        nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=visited_nodes, 
                               node_color=theme['visited'], node_size=node_size, edgecolors=theme['text'], linewidths=1)
        
    # Draw Frontier (Exclude visited if any overlap)
    if frontier_nodes:
         unique_frontier = list(set(frontier_nodes)) 
         unique_frontier = [n for n in unique_frontier if n not in visited_nodes]
         if unique_frontier:
            nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=unique_frontier, 
                                   node_color=theme['frontier'], node_size=node_size, edgecolors=theme['text'], linewidths=1)

    # Draw Current
    if current_node:
        nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=[current_node], 
                               node_color=theme['current'], node_size=node_size*1.2, edgecolors=theme['text'], linewidths=2)

    # Re-draw labels to be on top if small
    if G.number_of_nodes() < 50:
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_family='sans-serif', font_weight='bold', font_color=theme['text'])
    
def visualize_result(G, pos, path, visited_nodes, algo_name, cost, ax=None, theme=None):
    """
    Draws the final result on a given axes or creates new figure.
    """
    if theme is None:
        theme = DEFAULT_THEME

    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 6))
        
    ax.clear()
    title = f"{algo_name} Finished - Cost: {cost}"
    draw_graph_base(G, pos, ax, title, theme)
    
    node_size = get_node_size(G)
    
    # Highlight Visited
    nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=visited_nodes, node_color=theme['visited'], node_size=node_size, edgecolors=theme['text'], linewidths=1)
    
    # Highlight Path
    if path:
        nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=path, node_color=theme['path'], node_size=node_size, edgecolors='#1B5E20', linewidths=2)
        
        # Edges
        path_edges = list(zip(path, path[1:]))
        width = 2 if G.number_of_nodes() > 50 else 4
        nx.draw_networkx_edges(G, pos, ax=ax, edgelist=path_edges, width=width, edge_color=theme['path'], arrows=G.is_directed())

    if G.number_of_nodes() < 50:
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_family='sans-serif', font_weight='bold', font_color=theme['text'])
