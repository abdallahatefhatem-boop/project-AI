import graph_setup
import algorithms
import visualize
import explanations
import matplotlib.pyplot as plt

def main():
    print("Welcome to the AI Search Algorithms Educational Project")
    print("=====================================================")
    
    # 1. Setup Graph
    G, pos, heuristics = graph_setup.get_graph()
    print("Graph initialized with custom weights and heuristics.")
    
    # Get text content
    algo_explanations = explanations.get_explanations()
    
    # List of algorithms to run
    # Format: (name, function_call)
    runner = [
        ("DFS", lambda: algorithms.dfs(G, 'S', 'G')),
        ("BFS", lambda: algorithms.bfs(G, 'S', 'G')),
        ("UCS", lambda: algorithms.ucs(G, 'S', 'G')),
        ("A*", lambda: algorithms.a_star(G, 'S', 'G', heuristics))
    ]
    
    # 2. Run and Visualize each
    for name, func in runner:
        print(f"\n\n{'#'*30}")
        print(f"Running {name}...")
        print(f"{'#'*30}")
        
        # Explain
        print(algo_explanations.get(name, "No explanation available."))
        
        # Execute
        path, visited_order, cost, steps_log = func()
        
        if path:
            print(f"SUCCESS: Path found: {path} with Cost: {cost}")
        else:
            print("FAILURE: No path found.")
            
        # Step-by-Step Log
        visualize.visualize_step_by_step(G, pos, name, steps_log)
        
        # Visual Plot
        print(f"Displaying visualization for {name}...")
        visualize.visualize_result(G, pos, path, visited_order, name, cost)
    
    # 3. Comparison and Conclusion
    print("\n\n" + explanations.get_comparison_table())
    print("\n" + explanations.get_conclusion())
    
    print("\nProject execution finished.")

if __name__ == "__main__":
    main()
