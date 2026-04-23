# Schelling Segregation Model Simulation

A Python-based, interactive simulation of Thomas Schelling's classic segregation model. This project demonstrates how even a slight individual preference for similar neighbors can lead to massive, macro-level segregation across a city.

## 📌 Features
* **Interactive Parameters:** Manually set the similarity threshold and the ratio of empty homes before every run via the terminal.
* **Real-Time Visualization:** Watch the agents relocate frame-by-frame on a 2D grid using Matplotlib.
* **Live Metrics Tracking:** Tracks the exact percentage of satisfied agents and the overall Segregation Index dynamically as the simulation progresses.
* **Phase Transitions:** Easily test tipping points (e.g., comparing a 30% tolerance to a 60% tolerance) to observe drastic changes in neighborhood clustering.

## ⚙️ Prerequisites

To run this simulation, you need Python installed on your machine along with `numpy` and `matplotlib`.

1. Clone this repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/Schelling_segregation_model.git](https://github.com/YOUR-USERNAME/Schelling_segregation_model.git)
   cd Schelling_segregation_model

   🚀 Usage
Run the main Python script from your terminal:

Bash
python schelling_segregation.py
Upon launching, the terminal will prompt you to enter your initial conditions:

Similarity Threshold (%): The minimum percentage of same-type neighbors an agent requires to be "satisfied" (e.g., enter 40 for 40%).

Empty Homes (%): The percentage of the city grid left blank for agents to move into (e.g., enter 20 for 20%).

Once you hit Enter, the visualizer window will open and the simulation will begin animating automatically. The simulation stops when a perfect equilibrium is reached (100% satisfaction) or when no more moves are physically possible.

🧠 How the Model Works
The model evaluates a 2D grid representing a city where:

Agents: Represented by distinct colors (e.g., Red and Blue).

Neighborhood: Evaluated using a Moore neighborhood (the 8 surrounding cells: up, down, left, right, and diagonals).

Rules of Movement: If an agent evaluates their surroundings and finds that the ratio of "same-type" neighbors to total occupied neighbors is strictly less than their personal Similarity Threshold, they become unsatisfied. On the next tick, they will relocate to a randomly selected empty cell.

Understanding the Metrics:
% Satisfied: The percentage of the total population that is currently happy with their neighborhood.

Segregation Index: The average percentage of same-type neighbors across the entire population. (Notice how even a low personal threshold like 40% usually results in a massive macro-segregation index of 70-80%!).

🔭 Future Enhancements
Implementing distance-based biased relocation (agents look for the nearest empty cell rather than a random one).

Adding an arbitrary number of distinct agent populations.

Plotting a phase-transition graph summarizing thousands of simulations to pinpoint the exact mathematical tipping point.
