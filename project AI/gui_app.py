import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import algorithms
import visualize
import domains
import metrics
import explanations
import networkx as nx

# --- Theme Configuration ---
THEMES = {
    'light': {
        'bg_main': '#F5F7FA',       # Very light grey/blue
        'bg_sidebar': '#FFFFFF',    # White
        'fg_text': '#2D3748',       # Dark Grey
        'fg_subtext': '#718096',    # Medium Grey
        'accent': '#3182CE',        # Blue
        'accent_hover': '#2B6CB0',
        'button_fg': '#FFFFFF',
        'border': '#E2E8F0',
        # Graph Colors
        'graph_bg': '#F5F7FA',
        'graph_node_default': '#E2E8F0',
        'graph_node_start': '#48BB78',
        'graph_node_goal': '#F56565',
        'graph_visited': '#FEFCBF', # Light Yellow
        'graph_frontier': '#BEE3F8', # Light Blue
        'graph_current': '#FBD38D', # Light Orange
        'graph_path': '#38A169',    # Green
        'graph_edge': '#CBD5E0',
        'graph_text': '#2D3748'
    },
    'dark': {
        'bg_main': '#1A202C',       # Dark Navy
        'bg_sidebar': '#2D3748',    # Lighter Navy
        'fg_text': '#F7FAFC',       # Off-white
        'fg_subtext': '#A0AEC0',    # Grey
        'accent': '#63B3ED',        # Light Blue
        'accent_hover': '#4299E1',
        'button_fg': '#1A202C',     # Dark text on accent
        'border': '#4A5568',
        # Graph Colors
        'graph_bg': '#1A202C',
        'graph_node_default': '#4A5568',
        'graph_node_start': '#48BB78',
        'graph_node_goal': '#F56565',
        'graph_visited': '#D69E2E', # Darker Yellow
        'graph_frontier': '#3182CE', # Blue
        'graph_current': '#DD6B20', # Orange
        'graph_path': '#48BB78',    # Green
        'graph_edge': '#718096',
        'graph_text': '#E2E8F0'
    }
}

class ModernSearchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Search Explorer")
        self.root.geometry("1400x900")
        self.root.minsize(1000, 700)
        
        # State
        self.current_theme = 'light'
        self.animating = False
        self.paused = False
        self.animation_job = None
        self.tracker = metrics.MetricsTracker()
        self.algo_explanations = explanations.get_explanations()
        
        # UI Setup
        self.setup_styles()
        self.create_layout()
        # Load Initial Data
        self.load_domain_data()
        
        self.apply_theme(self.current_theme)
        
    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam') # Good base for customization
        
        # Fonts
        self.font_header = ("Segoe UI", 18, "bold")
        self.font_sub = ("Segoe UI", 10)
        self.font_body = ("Segoe UI", 10)
        self.font_bold = ("Segoe UI", 10, "bold")
        
    def create_layout(self):
        # Main Container (Grid)
        self.root.grid_columnconfigure(1, weight=1) # Right side expands
        self.root.grid_rowconfigure(0, weight=1)    # Full height
        
        # --- Sidebar (Left) ---
        self.sidebar = tk.Frame(self.root, width=320, padx=20, pady=20)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False) # Fixed width
        
        # Title
        self.lbl_title = tk.Label(self.sidebar, text="AI Search\nExplorer", font=("Segoe UI", 24, "bold"), anchor="w", justify="left")
        self.lbl_title.pack(fill="x", pady=(0, 20))
        
        # Domain Selection
        self.create_section_label(self.sidebar, "PROBLEM DOMAIN")
        
        self.domain_var = tk.StringVar()
        domain_opts = ["Tree", "Maze (10x10)", "Maze (Large 20x20)", "Knight's Path (8x8)"]
        self.domain_combo = ttk.Combobox(self.sidebar, textvariable=self.domain_var, values=domain_opts, state="readonly", font=self.font_body)
        self.domain_combo.current(3) # Default to Knight's Path
        self.domain_combo.pack(fill="x", pady=(5, 20))
        self.domain_combo.bind("<<ComboboxSelected>>", self.on_domain_change)
        
        # Algorithms
        self.create_section_label(self.sidebar, "ALGORITHMS")
        
        self.algo_btns_frame = tk.Frame(self.sidebar, bg="") # bg irrelevant, handled by theme
        self.algo_btns_frame.pack(fill="x", pady=(5, 20))
        
        algos = [("Depth First (DFS)", "DFS"), ("Breadth First (BFS)", "BFS"), 
                 ("Uniform Cost (UCS)", "UCS"), ("A* Search", "A*")]
        for text, key in algos:
            btn = tk.Button(self.algo_btns_frame, text=text, font=self.font_body, relief="flat", padx=10, pady=8, anchor="w", cursor="hand2")
            btn.config(command=lambda k=key: self.start_algorithm(k))
            btn.pack(fill="x", pady=2)
            # Hover effect binding could go here
            
        # Comparison & Tools
        self.create_section_label(self.sidebar, "TOOLS")
        
        self.btn_compare = tk.Button(self.sidebar, text="Run All & Compare", font=self.font_bold, relief="flat", padx=10, pady=10, cursor="hand2", command=self.run_all_and_compare)
        self.btn_compare.pack(fill="x", pady=(5, 5))
        
        self.btn_reset = tk.Button(self.sidebar, text="Reset Graph", font=self.font_body, relief="flat", padx=10, pady=8, cursor="hand2", command=self.reset_graph)
        self.btn_reset.pack(fill="x", pady=2)

        self.btn_pause = tk.Button(self.sidebar, text="Pause", font=self.font_body, relief="flat", padx=10, pady=8, cursor="hand2", command=self.toggle_pause)
        self.btn_pause.pack(fill="x", pady=2)
        
        # Theme Toggle (Bottom)
        tk.Label(self.sidebar, text="", height=1).pack(fill="both", expand=True) # Spacer
        self.btn_theme = tk.Button(self.sidebar, text="Toggle Dark Mode", font=self.font_body, relief="solid", bd=1, padx=10, pady=5, cursor="hand2", command=self.toggle_theme)
        self.btn_theme.pack(fill="x", side="bottom")

        # --- Main Content (Right) ---
        self.main_area = tk.Frame(self.root)
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.grid_rowconfigure(0, weight=3) # Vis takes most space
        self.main_area.grid_rowconfigure(1, weight=1) # Log takes less
        self.main_area.grid_columnconfigure(0, weight=1)
        
        # Visualization
        self.vis_frame = tk.Frame(self.main_area)
        self.vis_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        self.fig, self.ax = plt.subplots(figsize=(8, 6), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.vis_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Info/Log Panel
        self.log_frame = tk.Frame(self.main_area, padx=20, pady=10)
        self.log_frame.grid(row=1, column=0, sticky="nsew", pady=(0, 20))
        
        self.create_section_label(self.log_frame, "DETAILS & LOGS")
        
        self.log_text = tk.Text(self.log_frame, height=8, font=("Consolas", 10), state="normal", relief="flat", padx=10, pady=10)
        self.log_text.pack(fill="both", expand=True)
        
        # Scrollbar for log
        scrollbar = ttk.Scrollbar(self.log_text, orient="vertical", command=self.log_text.yview)
        # We can't easily pack scrollbar *inside* text widget without a container, but simplified for now:
        # self.log_text.configure(yscrollcommand=scrollbar.set)
        
    def create_section_label(self, parent, text):
        lbl = tk.Label(parent, text=text, font=("Segoe UI", 9, "bold"), anchor="w")
        lbl.pack(fill="x", pady=(5, 5))
        return lbl

    def apply_theme(self, theme_name):
        self.current_theme = theme_name
        colors = THEMES[theme_name]
        
        # Root & Main Frames
        self.root.configure(bg=colors['bg_main'])
        self.main_area.configure(bg=colors['bg_main'])
        self.vis_frame.configure(bg=colors['bg_main'])
        self.log_frame.configure(bg=colors['bg_main'])
        
        # Sidebar
        self.sidebar.configure(bg=colors['bg_sidebar'])
        self.lbl_title.configure(bg=colors['bg_sidebar'], fg=colors['fg_text'])
        
        # Labels in Sidebar
        for widget in self.sidebar.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=colors['bg_sidebar'], fg=colors['fg_subtext'])
        # Exception for main title
        self.lbl_title.configure(fg=colors['accent'])
        
        # Buttons in Sidebar
        # Initial generic styling
        for widget in self.sidebar.winfo_children():
            if isinstance(widget, tk.Button):
                widget.configure(bg=colors['bg_sidebar'], fg=colors['fg_text'], activebackground=colors['bg_main'], activeforeground=colors['fg_text'])
        
        # Specific Button Styling
        # Algo Container
        self.algo_btns_frame.configure(bg=colors['bg_sidebar'])
        for btn in self.algo_btns_frame.winfo_children():
            btn.configure(bg=colors['bg_sidebar'], fg=colors['fg_text'], activebackground=colors['bg_main'])
            
        # Compare Button (Accent)
        self.btn_compare.configure(bg=colors['accent'], fg='#FFFFFF', activebackground=colors['accent_hover'], activeforeground='#FFFFFF')
        
        # Theme Button
        self.btn_theme.configure(bg=colors['bg_sidebar'], fg=colors['fg_text'], bd=0, highlightthickness=1)
        self.btn_theme.config(text="Switch to Light Mode" if theme_name == 'dark' else "Switch to Dark Mode")

        # Logs
        self.log_text.configure(bg=colors['bg_sidebar'], fg=colors['fg_text'], insertbackground=colors['fg_text'])
        # Log Label
        for widget in self.log_frame.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=colors['bg_main'], fg=colors['fg_subtext'])
                
        # Matplotlib uses the theme
        self.refresh_visualization(title="Theme Changed")

    def toggle_theme(self):
        new_theme = 'dark' if self.current_theme == 'light' else 'light'
        self.apply_theme(new_theme)
        
    def log(self, dim_msg, bright_msg=""):
        self.log_text.insert(tk.END, f"> {dim_msg} {bright_msg}\n")
        self.log_text.see(tk.END)
        
    def load_domain_data(self):
        domain_name = self.domain_var.get()
        self.G, self.pos, self.heuristics, self.start_node, self.goal_node = domains.get_domain(domain_name)
        self.stop_animation()
        self.tracker.clear()
        self.refresh_visualization(f"Domain: {domain_name}")
        self.log(f"Loaded Domain:", domain_name)
        
    def refresh_visualization(self, title=""):
        t = THEMES[self.current_theme]
        graph_theme = {
            'background': t['graph_bg'],
            'node_default': t['graph_node_default'],
            'node_start': t['graph_node_start'],
            'node_goal': t['graph_node_goal'],
            'visited': t['graph_visited'],
            'frontier': t['graph_frontier'],
            'current': t['graph_current'],
            'path': t['graph_path'],
            'edge_default': t['graph_edge'],
            'text': t['graph_text']
        }
        
        self.ax.clear()
        visualize.draw_graph_base(self.G, self.pos, self.ax, title, theme=graph_theme)
        self.canvas.draw()
        
    def on_domain_change(self, event):
        self.load_domain_data()
        
    def reset_graph(self):
        self.load_domain_data()
        
    def toggle_pause(self):
        if not self.animating: return
        self.paused = not self.paused
        self.btn_pause.config(text="Resume" if self.paused else "Pause")
        
    def stop_animation(self):
        self.animating = False
        if self.animation_job:
            self.root.after_cancel(self.animation_job)
            self.animation_job = None
            
    def start_algorithm(self, algo_key):
        self.stop_animation()
        self.paused = False
        self.btn_pause.config(text="Pause")
        self.log(f"Running algorithm:", algo_key)
        
        try:
            if algo_key == "A*":
                path, visited, cost, log, t = algorithms.a_star(self.G, self.start_node, self.goal_node, self.heuristics)
            elif algo_key == "DFS":
                path, visited, cost, log, t = algorithms.dfs(self.G, self.start_node, self.goal_node)
            elif algo_key == "BFS":
                path, visited, cost, log, t = algorithms.bfs(self.G, self.start_node, self.goal_node)
            elif algo_key == "UCS":
                path, visited, cost, log, t = algorithms.ucs(self.G, self.start_node, self.goal_node)
            
            self.tracker.log_result(algo_key, path, visited, cost, t)
            
            # Setup Animation
            self.steps_log = log
            self.final_path = path
            self.final_cost = cost
            self.algo_name = algo_key
            self.current_step_index = 0
            self.animating = True
            self.animate_step()
            
        except Exception as e:
            self.log("Error:", str(e))
            print(e)
            
    def animate_step(self):
        if not self.animating: return
        
        if self.paused:
             self.animation_job = self.root.after(100, self.animate_step)
             return

        
        total_steps = len(self.steps_log)
        delay = 200
        if total_steps > 100: delay = 50
        if total_steps > 500: delay = 10
        if total_steps > 1000: delay = 1
        
        step_inc = 1
        if total_steps > 200: step_inc = 5
        
        if self.current_step_index < total_steps:
            step_data = self.steps_log[self.current_step_index]
            
            t = THEMES[self.current_theme]
            graph_theme = {
                'background': t['graph_bg'],
                'node_default': t['graph_node_default'],
                'node_start': t['graph_node_start'],
                'node_goal': t['graph_node_goal'],
                'visited': t['graph_visited'],
                'frontier': t['graph_frontier'],
                'current': t['graph_current'],
                'path': t['graph_path'],
                'edge_default': t['graph_edge'],
                'text': t['graph_text']
            }
            
            visualize.draw_step(self.G, self.pos, self.ax, step_data, f"{self.algo_name} Running...", theme=graph_theme)
            self.canvas.draw()
            
            self.current_step_index += step_inc
            self.animation_job = self.root.after(delay, self.animate_step)
        else:
            self.show_final_result()
            self.animating = False
            self.log(f"{self.algo_name} Complete.", f"Cost: {self.final_cost}")
            
    def show_final_result(self):
        t = THEMES[self.current_theme]
        graph_theme = {
                'background': t['graph_bg'],
                'node_default': t['graph_node_default'],
                'node_start': t['graph_node_start'],
                'node_goal': t['graph_node_goal'],
                'visited': t['graph_visited'],
                'frontier': t['graph_frontier'],
                'current': t['graph_current'],
                'path': t['graph_path'],
                'edge_default': t['graph_edge'],
                'text': t['graph_text']
            }
        
        visualize.visualize_result(self.G, self.pos, self.final_path, self.steps_log[-1]['visited'], self.algo_name, self.final_cost, self.ax, theme=graph_theme)
        self.canvas.draw()

    def run_all_and_compare(self):
        self.tracker.clear()
        self.log("Running all algorithms...", "")
        
        for algo in ["DFS", "BFS", "UCS", "A*"]:
            try:
                if algo == "A*":
                    path, visited, cost, log, t = algorithms.a_star(self.G, self.start_node, self.goal_node, self.heuristics)
                elif algo == "DFS":
                    path, visited, cost, log, t = algorithms.dfs(self.G, self.start_node, self.goal_node)
                elif algo == "BFS":
                    path, visited, cost, log, t = algorithms.bfs(self.G, self.start_node, self.goal_node)
                elif algo == "UCS":
                    path, visited, cost, log, t = algorithms.ucs(self.G, self.start_node, self.goal_node)
                self.tracker.log_result(algo, path, visited, cost, t)
            except Exception as e:
                print(e)
                
        self.show_comparison_window()
        self.log("Comparison Complete.", "Check popup.")

    def show_comparison_window(self):
        win = tk.Toplevel(self.root)
        win.title("Algorithm Comparison")
        win.geometry("1100x600")
        win.configure(bg=THEMES[self.current_theme]['bg_main'])
        
        # We can implement a similar theme application for the popup here
        # For brevity, sticking to matplotlib defaults for the popup figures but ensuring background matches
        
        fig_table = self.tracker.generate_table_plot()
        if fig_table:
            fig_table.patch.set_facecolor(THEMES[self.current_theme]['bg_main'])
            canvas_table = FigureCanvasTkAgg(fig_table, master=win)
            canvas_table.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)
            canvas_table.draw()
            
        fig_charts = self.tracker.generate_bar_charts()
        if fig_charts:
            fig_charts.patch.set_facecolor(THEMES[self.current_theme]['bg_main'])
            canvas_charts = FigureCanvasTkAgg(fig_charts, master=win)
            canvas_charts.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
            canvas_charts.draw()

        # Summary Text
        summary_text = self.tracker.get_summary()
        lbl_summary = tk.Label(win, text=summary_text, font=("Segoe UI", 11, "bold"), justify="left", bg=THEMES[self.current_theme]['bg_main'], fg=THEMES[self.current_theme]['fg_text'], padx=20, pady=20)
        lbl_summary.pack(side=tk.TOP, fill="x")

def main():
    root = tk.Tk()
    app = ModernSearchGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
