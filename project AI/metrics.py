import matplotlib.pyplot as plt
import pandas as pd
import six

class MetricsTracker:
    def __init__(self):
        self.results = []

    def log_result(self, algo_name, path, visited_nodes, cost, time_taken):
        """
        Logs the result of a single algorithm run.
        """
        path_len = len(path) if path else 0
        nodes_expanded = len(visited_nodes)
        
        self.results.append({
            'Algorithm': algo_name,
            'Path Cost': cost,
            'Path Length': path_len,
            'Nodes Expanded': nodes_expanded,
            'Time (s)': time_taken
        })

    def clear(self):
        self.results = []

    def get_dataframe(self):
        return pd.DataFrame(self.results)

    def generate_table_plot(self):
        """
        Returns a matplotlib figure containing the comparison table.
        """
        df = self.get_dataframe()
        if df.empty:
            return None
        
        # Round floats
        df['Time (s)'] = df['Time (s)'].apply(lambda x: f"{x:.5f}")
        
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.axis('tight')
        ax.axis('off')
        
        # Color the header and cells
        the_table = ax.table(cellText=df.values, colLabels=df.columns, loc='center', cellLoc='center')
        the_table.auto_set_font_size(False)
        the_table.set_fontsize(10)
        the_table.scale(1.2, 1.2)
        
        return fig

    def generate_bar_charts(self):
        """
        Returns a matplotlib figure with bar charts comparing metrics.
        """
        df = self.get_dataframe()
        if df.empty:
            return None
            
        fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))
        fig.suptitle('Algorithm Comparison', fontsize=16)
        
        # 1. Cost Comparison
        df.plot(kind='bar', x='Algorithm', y='Path Cost', ax=ax1, color='#FF7043', legend=False)
        ax1.set_title('Path Cost (Lower is Better)')
        ax1.set_ylabel('Cost')
        ax1.tick_params(axis='x', rotation=45)
        
        # 2. Nodes Expanded
        df.plot(kind='bar', x='Algorithm', y='Nodes Expanded', ax=ax2, color='#42A5F5', legend=False)
        ax2.set_title('Nodes Expanded (Efficiency)')
        ax2.set_ylabel('Count')
        ax2.tick_params(axis='x', rotation=45)
        
        # 3. Time
        df.plot(kind='bar', x='Algorithm', y='Time (s)', ax=ax3, color='#66BB6A', legend=False)
        ax3.set_title('Execution Time (Performance)')
        ax3.set_ylabel('Seconds')
        plt.tight_layout()
        return fig

    def get_summary(self):
        """
        Returns a textual summary of the best algorithms.
        """
        df = self.get_dataframe()
        if df.empty:
            return "No data available."
            
        summary = []
        
        # 1. Best Cost
        min_cost = df['Path Cost'].min()
        best_cost_algos = df[df['Path Cost'] == min_cost]['Algorithm'].tolist()
        summary.append(f"Lowest Path Cost: {min_cost} ({', '.join(best_cost_algos)})")
        
        # 2. Least Nodes
        min_nodes = df['Nodes Expanded'].min()
        best_nodes_algos = df[df['Nodes Expanded'] == min_nodes]['Algorithm'].tolist()
        summary.append(f"Most Efficient (Nodes): {min_nodes} ({', '.join(best_nodes_algos)})")
        
        # 3. Fastest Time
        # Ensure time is float for comparison
        df['Time (s)'] = df['Time (s)'].astype(float)
        min_time = df['Time (s)'].min()
        best_time_algos = df[df['Time (s)'] == min_time]['Algorithm'].tolist()
        summary.append(f"Fastest Execution: {min_time:.5f}s ({', '.join(best_time_algos)})")
        
        return "\n".join(summary)
