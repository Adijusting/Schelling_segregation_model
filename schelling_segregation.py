import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap
import random

class SchellingModel:
    def __init__(self, size=50, empty_ratio=0.20, similarity_threshold=0.45, n_types=2):
        self.size = size
        self.empty_ratio = empty_ratio
        self.threshold = similarity_threshold
        self.n_types = n_types
        
        # Initialize grid
        self.grid = np.zeros((self.size, self.size), dtype=int)
        self.empty_cells = []
        
        # Metrics tracking
        self.satisfied_pct_history = []
        self.segregation_idx_history = []
        self.moves_history = []
        
        # Populate
        self.populate_grid()
        
    def populate_grid(self):
        n_cells = self.size * self.size
        n_empty = int(n_cells * self.empty_ratio)
        n_agents = n_cells - n_empty
        
        agents = np.random.randint(1, self.n_types + 1, size=n_agents)
        empty = np.zeros(n_empty, dtype=int)
        
        all_cells = np.concatenate([agents, empty])
        np.random.shuffle(all_cells)
        
        self.grid = all_cells.reshape((self.size, self.size))
        
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i, j] == 0:
                    self.empty_cells.append((i, j))

    def is_satisfied(self, r, c):
        agent_type = self.grid[r, c]
        if agent_type == 0:
            return True, 1.0
            
        same_type = 0
        total_neighbors = 0
        
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.size and 0 <= nc < self.size:
                    neighbor_type = self.grid[nr, nc]
                    if neighbor_type != 0:
                        total_neighbors += 1
                        if neighbor_type == agent_type:
                            same_type += 1
                            
        if total_neighbors == 0:
            return True, 1.0
            
        similarity_ratio = same_type / total_neighbors
        return similarity_ratio >= self.threshold, similarity_ratio

    def step(self):
        unsatisfied_agents = []
        total_agents = 0
        total_similarity = 0.0
        
        # 1. Identify all unsatisfied agents
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r, c] != 0:
                    total_agents += 1
                    satisfied, sim_ratio = self.is_satisfied(r, c)
                    total_similarity += sim_ratio
                    if not satisfied:
                        unsatisfied_agents.append((r, c))
                        
        moves_made = len(unsatisfied_agents)
        
        # 2. Relocate unsatisfied agents to random empty cells
        random.shuffle(unsatisfied_agents)
        for old_r, old_c in unsatisfied_agents:
            if not self.empty_cells:
                break 
                
            empty_idx = random.randint(0, len(self.empty_cells) - 1)
            new_r, new_c = self.empty_cells.pop(empty_idx)
            
            # Swap
            self.grid[new_r, new_c] = self.grid[old_r, old_c]
            self.grid[old_r, old_c] = 0
            
            self.empty_cells.append((old_r, old_c))
            
        # 3. Calculate and store metrics
        if total_agents > 0:
            pct_satisfied = ((total_agents - moves_made) / total_agents) * 100
            segregation_idx = (total_similarity / total_agents) * 100
        else:
            pct_satisfied = 100
            segregation_idx = 100
            
        self.satisfied_pct_history.append(pct_satisfied)
        self.segregation_idx_history.append(segregation_idx)
        self.moves_history.append(moves_made)
        
        return moves_made

class SchellingVisualizer:
    def __init__(self, model):
        self.model = model
        self.fig, (self.ax_grid, self.ax_metrics) = plt.subplots(1, 2, figsize=(12, 6))
        self.fig.suptitle(f"Schelling Segregation Model (Threshold: {self.model.threshold*100}%)")
        
        colors = ['white', '#e74c3c', '#3498db', '#2ecc71', '#f1c40f'] 
        self.cmap = ListedColormap(colors[:self.model.n_types + 1])
        self.mat = self.ax_grid.matshow(self.model.grid, cmap=self.cmap, vmin=0, vmax=self.model.n_types)
        self.ax_grid.set_xticks([])
        self.ax_grid.set_yticks([])
        self.ax_grid.set_title("City Grid")
        
        self.ax_metrics.set_xlim(0, 50) 
        self.ax_metrics.set_ylim(0, 105)
        self.ax_metrics.set_title("Real-time Metrics")
        self.ax_metrics.set_xlabel("Iteration")
        self.ax_metrics.set_ylabel("Percentage (%)")
        
        self.line_sat, = self.ax_metrics.plot([], [], label='% Satisfied', color='green', lw=2)
        self.line_seg, = self.ax_metrics.plot([], [], label='Segregation Index', color='purple', lw=2)
        self.ax_metrics.legend()
        
        self.iteration = 0

    def update(self, frame):
        moves = self.model.step()
        self.iteration += 1
        
        # Force a copy of the array so Matplotlib knows it changed
        self.mat.set_data(self.model.grid.copy())
        
        x_data = list(range(1, self.iteration + 1))
        self.line_sat.set_data(x_data, self.model.satisfied_pct_history)
        self.line_seg.set_data(x_data, self.model.segregation_idx_history)
        
        if self.iteration > 50:
            self.ax_metrics.set_xlim(0, self.iteration + 10)
            
        self.ax_grid.set_xlabel(f"Iteration: {self.iteration} | Moves: {moves}")
        
        # Force UI update
        self.fig.canvas.draw_idle()
        
        if moves == 0:
            self.ani.event_source.stop()
            print(f"Equilibrium reached at iteration {self.iteration}")
            
        return [self.mat, self.line_sat, self.line_seg]

    def animate(self):
        self.ani = animation.FuncAnimation(
            self.fig, self.update, frames=200, interval=200, blit=False, repeat=False
        )
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    print("Starting simulation with 60% threshold...")
    
    # Hardcoded values: 60% threshold (0.60) and 20% empty homes (0.20)
    model = SchellingModel(
        size=50, 
        empty_ratio=0.30, 
        similarity_threshold=0.70, 
        n_types=2
    )
    
    viz = SchellingVisualizer(model)
    viz.animate()