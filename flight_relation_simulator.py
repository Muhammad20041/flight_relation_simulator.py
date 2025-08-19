# Discrete Math Relations Project
# Interactive Flight Network Simulator
# Features: GUI, adjacency matrix, relation properties, transitive closure, path finder
# Requires: Python3, networkx, matplotlib

import tkinter as tk
from tkinter import messagebox, simpledialog
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class FlightNetworkApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Flight Network Simulator - Relations in Discrete Math")
        self.master.geometry("1200x700")
        self.master.resizable(False, False)

        # --- Initialize Data ---
        self.cities = ["Yangon", "Bangkok", "Singapore", "Kuala Lumpur", "Tokyo"]
        self.routes = {
            ("Yangon", "Bangkok"),
            ("Bangkok", "Singapore"),
            ("Singapore", "Kuala Lumpur"),
            ("Kuala Lumpur", "Tokyo"),
            ("Tokyo", "Yangon")
        }

        # --- Setup GUI Frames ---
        self.left_frame = tk.Frame(master, width=400, height=700, bg="#f0f0f0")
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.right_frame = tk.Frame(master, width=800, height=700, bg="#ffffff")
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # --- Left Frame Widgets ---
        tk.Label(self.left_frame, text="Cities & Flights", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        self.city_listbox = tk.Listbox(self.left_frame, height=10)
        self.city_listbox.pack(pady=5, padx=10)
        self.update_city_listbox()

        tk.Button(self.left_frame, text="Add City", command=self.add_city).pack(pady=5)
        tk.Button(self.left_frame, text="Remove City", command=self.remove_city).pack(pady=5)

        tk.Label(self.left_frame, text="Flights (Relation)", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)
        self.flight_listbox = tk.Listbox(self.left_frame, height=10)
        self.flight_listbox.pack(pady=5, padx=10)
        self.update_flight_listbox()

        tk.Button(self.left_frame, text="Add Flight", command=self.add_flight).pack(pady=5)
        tk.Button(self.left_frame, text="Remove Flight", command=self.remove_flight).pack(pady=5)

        tk.Label(self.left_frame, text="Relation Operations", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)
        tk.Button(self.left_frame, text="Check Properties", command=self.check_properties).pack(pady=5)
        tk.Button(self.left_frame, text="Show Adjacency Matrix", command=self.show_matrix).pack(pady=5)
        tk.Button(self.left_frame, text="Show Transitive Closure", command=self.show_closure).pack(pady=5)

        tk.Label(self.left_frame, text="Path Finder", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)
        tk.Button(self.left_frame, text="Find Paths", command=self.find_paths_gui).pack(pady=5)

        tk.Button(self.left_frame, text="Visualize Network", command=self.visualize_network).pack(pady=20)

        # --- Right Frame Canvas for Graph ---
        self.figure = plt.Figure(figsize=(8, 7), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.right_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.update_graph()

    # --- Update Listboxes ---
    def update_city_listbox(self):
        self.city_listbox.delete(0, tk.END)
        for city in self.cities:
            self.city_listbox.insert(tk.END, city)

    def update_flight_listbox(self):
        self.flight_listbox.delete(0, tk.END)
        for route in self.routes:
            self.flight_listbox.insert(tk.END, f"{route[0]} → {route[1]}")

    # --- Add / Remove Cities ---
    def add_city(self):
        city = simpledialog.askstring("Add City", "Enter city name:")
        if city and city not in self.cities:
            self.cities.append(city)
            self.update_city_listbox()
        else:
            messagebox.showwarning("Warning", "City already exists or invalid input.")

    def remove_city(self):
        selected = self.city_listbox.curselection()
        if selected:
            city = self.city_listbox.get(selected[0])
            self.cities.remove(city)
            # Remove all flights related to this city
            self.routes = {r for r in self.routes if r[0] != city and r[1] != city}
            self.update_city_listbox()
            self.update_flight_listbox()
            self.update_graph()
        else:
            messagebox.showwarning("Warning", "Select a city to remove.")

    # --- Add / Remove Flights ---
    def add_flight(self):
        start = simpledialog.askstring("Add Flight", "From city:")
        end = simpledialog.askstring("Add Flight", "To city:")
        if start in self.cities and end in self.cities:
            self.routes.add((start, end))
            self.update_flight_listbox()
            self.update_graph()
        else:
            messagebox.showwarning("Warning", "Cities must exist in network.")

    def remove_flight(self):
        selected = self.flight_listbox.curselection()
        if selected:
            flight_text = self.flight_listbox.get(selected[0])
            start, end = flight_text.split(" → ")
            self.routes.discard((start, end))
            self.update_flight_listbox()
            self.update_graph()
        else:
            messagebox.showwarning("Warning", "Select a flight to remove.")

    # --- Build adjacency matrix ---
    def build_matrix(self):
        size = len(self.cities)
        matrix = [[0]*size for _ in range(size)]
        for i, u in enumerate(self.cities):
            for j, v in enumerate(self.cities):
                if (u, v) in self.routes:
                    matrix[i][j] = 1
        return matrix

    # --- Check properties ---
    def check_properties(self):
        matrix = self.build_matrix()
        reflexive = all((i,i) in [(self.cities.index(a), self.cities.index(b)) for (a,b) in self.routes] for i in range(len(self.cities)))
        symmetric = all((b,a) in self.routes for (a,b) in self.routes)
        antisymmetric = all(a==b or (b,a) not in self.routes for (a,b) in self.routes)
        transitive = True
        for a,b in self.routes:
            for c,d in self.routes:
                if b == c and (a,d) not in self.routes:
                    transitive = False
                    break

        messagebox.showinfo("Relation Properties",
                            f"Reflexive: {reflexive}\n"
                            f"Symmetric: {symmetric}\n"
                            f"Antisymmetric: {antisymmetric}\n"
                            f"Transitive: {transitive}")

    # --- Show adjacency matrix ---
    def show_matrix(self):
        matrix = self.build_matrix()
        text = "Adjacency Matrix:\n" + "    " + "  ".join(self.cities) + "\n"
        for i,row in enumerate(matrix):
            text += f"{self.cities[i]}  " + "  ".join(map(str,row)) + "\n"
        messagebox.showinfo("Adjacency Matrix", text)

    # --- Transitive closure ---
    def show_closure(self):
        matrix = self.build_matrix()
        n = len(matrix)
        closure = [row[:] for row in matrix]
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    closure[i][j] = closure[i][j] or (closure[i][k] and closure[k][j])
        text = "Transitive Closure:\n" + "    " + "  ".join(self.cities) + "\n"
        for i,row in enumerate(closure):
            text += f"{self.cities[i]}  " + "  ".join(map(str,row)) + "\n"
        messagebox.showinfo("Transitive Closure", text)

    # --- Find all paths ---
    def find_paths_gui(self):
        start = simpledialog.askstring("Find Paths", "Start city:")
        end = simpledialog.askstring("Find Paths", "End city:")
        if start in self.cities and end in self.cities:
            paths = self.find_paths(start, end)
            if paths:
                text = f"Paths from {start} to {end}:\n"
                for p in paths:
                    text += " → ".join(p) + "\n"
                messagebox.showinfo("Paths", text)
            else:
                messagebox.showinfo("Paths", "No paths found.")
        else:
            messagebox.showwarning("Warning", "Cities must exist in network.")

    def find_paths(self, start, end, path=[]):
        path = path + [start]
        if start == end:
            return [path]
        paths = []
        for (a,b) in self.routes:
            if a == start and b not in path:
                new_paths = self.find_paths(b, end, path)
                for np in new_paths:
                    paths.append(np)
        return paths

    # --- Visualize Network ---
    def visualize_network(self):
        self.update_graph()
        messagebox.showinfo("Graph", "Network visualization updated on the right panel.")

    def update_graph(self):
        self.ax.clear()
        G = nx.DiGraph()
        G.add_nodes_from(self.cities)
        G.add_edges_from(self.routes)
        pos = nx.spring_layout(G, seed=42)
        nx.draw(G, pos, ax=self.ax, with_labels=True, node_color="#87ceeb",
                node_size=2000, arrowsize=20, font_size=12)
        self.canvas.draw()

# --- Run the Application ---
if __name__ == "__main__":
    root = tk.Tk()
    app = FlightNetworkApp(root)
    root.mainloop()
