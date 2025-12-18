# AI Search Algorithm Explorer

A Python-based educational tool to visualize and compare standard AI search algorithms (DFS, BFS, UCS, A*) on various problem domains, including a specialized Chess Knight's Path puzzle.

## Features

*   **Interactive GUI**: Built with `tkinter` and `matplotlib` for real-time visualization.
*   **Search Algorithms**:
    *   **Depth First Search (DFS)**: Explores deep before wide.
    *   **Breadth First Search (BFS)**: Explores layer by layer (guarantees shortest path in unweighted graphs).
    *   **Uniform Cost Search (UCS)**: Explores lowest cost path (guarantees optimal path).
    *   **A* Search**: Uses heuristics to find optimal paths faster.
*   **Problem Domains**:
    *   **Knight's Path (Chess)**: Navigate a Knight on an 8x8 chessboard with random obstacles.
    *   **Maze (10x10 & 20x20)**: Perfect mazes generated via randomized DFS.
    *   **Tree**: Simple example graph structure.
*   **Metrics & Comparison**:
    *   Real-time step-by-step visualization of the search frontier and visited nodes.
    *   Post-run analysis of Path Cost, Nodes Expanded, and Execution Time.
    *   Comparison charts to evaluate algorithm performance.

## Installation

1.  **Prerequisites**: Ensure you have Python installed.
2.  **Dependencies**: Install the required packages.
    ```bash
    pip install matplotlib networkx pandas
    ```

## Usage

Run the main GUI application:

```bash
python gui_app.py
```

### How to Use
1.  **Select a Domain**: Choose "Knight's Path (8x8)" from the left sidebar to see the chess puzzle, or "Maze" for a standard maze.
2.  **Run an Algorithm**: Click on any algorithm button (e.g., "A* Search") to watch it solve the problem step-by-step.
3.  **Compare**: Click "Run All & Compare" to execute all algorithms and view a pop-up window with comparative charts and tables.
4.  **Control**: Use the "Pause/Resume" button to control the visualization speed.

## Project Structure

*   `gui_app.py`: Main entry point for the GUI application.
*   `algorithms.py`: Implementation of DFS, BFS, UCS, and A*.
*   `domains.py`: Logic for generating graphs (Chessboard, Mazes).
*   `visualize.py`: Matplotlib plotting logic, including the custom chessboard background.
*   `metrics.py`: Classes for tracking and plotting performance metrics.
*   `main.py`: CLI version of the runner (legacy).

## Algorithm Details

*   **Heuristics**:
    *   **Chess**: Uses Euclidean distance accounting for the Knight's L-shaped jump capability.
    *   **Maze**: Uses Manhattan distance.
