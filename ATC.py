import heapq
import time
import tkinter as tk
from tkinter import ttk, messagebox

# =============================
#  AIRPORT COORDINATES (for map)
# =============================
airport_coords = {
    'Delhi': (240, 80),
    'Mumbai': (160, 230),
    'Kolkata': (410, 140),
    'Chennai': (350, 300),
    'Bangalore': (280, 300)
}

# =============================
#  GRAPH DATA (with distances)
# =============================
airports = {
    'Delhi': {'Mumbai': 1400, 'Kolkata': 1500, 'Chennai': 2200},
    'Mumbai': {'Delhi': 1400, 'Chennai': 1030, 'Bangalore': 840},
    'Kolkata': {'Delhi': 1500, 'Chennai': 1650},
    'Chennai': {'Mumbai': 1030, 'Kolkata': 1650, 'Bangalore': 350},
    'Bangalore': {'Mumbai': 840, 'Chennai': 350}
}

# =============================
#  DIJKSTRA'S ALGORITHM
# =============================
def dijkstra(graph, start, target):
    pq = []
    heapq.heappush(pq, (0, start))
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    parent = {node: None for node in graph}

    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_node == target:
            break

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                parent[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    # Reconstruct path
    path = []
    node = target
    while node:
        path.insert(0, node)
        node = parent[node]

    return path, distances[target]

# =============================
#  GUI SETUP
# =============================
root = tk.Tk()
root.title("Advanced Air Traffic Control System")
root.geometry("750x560")
root.config(bg="#E8F1FF")

title = tk.Label(root, text="🛫 AIR TRAFFIC CONTROL - SHORTEST PATH SYSTEM",
                 font=("Arial", 16, "bold"), bg="#E8F1FF", fg="#003366")
title.pack(pady=10)

frame = tk.Frame(root, bg="#E8F1FF")
frame.pack()

start_var = tk.StringVar()
end_var = tk.StringVar()

tk.Label(frame, text="From Airport:", font=("Arial", 11), bg="#E8F1FF").grid(row=0, column=0, padx=5, pady=5)
start_box = ttk.Combobox(frame, textvariable=start_var, values=list(airports.keys()), width=20)
start_box.grid(row=0, column=1)
start_box.current(0)

tk.Label(frame, text="To Airport:", font=("Arial", 11), bg="#E8F1FF").grid(row=1, column=0, padx=5, pady=5)
end_box = ttk.Combobox(frame, textvariable=end_var, values=list(airports.keys()), width=20)
end_box.grid(row=1, column=1)
end_box.current(1)

# =============================
#  CANVAS (Map Display)
# =============================
canvas = tk.Canvas(root, width=620, height=370, bg="white", relief="solid", bd=2)
canvas.pack(pady=10)

# Draw Airports and Connections
for city, (x, y) in airport_coords.items():
    for dest, dist in airports.get(city, {}).items():
        x2, y2 = airport_coords[dest]
        canvas.create_line(x, y, x2, y2, fill="#AAAAAA")
        # Midpoint label for distance
        mx, my = (x + x2) / 2, (y + y2) / 2
        canvas.create_text(mx, my, text=str(dist), font=("Arial", 8), fill="gray")

for city, (x, y) in airport_coords.items():
    canvas.create_oval(x-6, y-6, x+6, y+6, fill="red")
    canvas.create_text(x, y-14, text=city, font=("Arial", 9, "bold"))

# =============================
#  EVENT HANDLERS
# =============================
def find_route():
    canvas.delete("pathline")
    start, end = start_var.get(), end_var.get()

    if start == end:
        messagebox.showwarning("Alert", "Both airports are the same!")
        return

    start_time = time.time()
    path, dist = dijkstra(airports, start, end)
    exec_time = (time.time() - start_time) * 1000

    result_text.set(f"Route: {' → '.join(path)}\n"
                    f"Total Distance: {dist} km\n"
                    f"Execution Time: {exec_time:.2f} ms")

    # Draw path
    for i in range(len(path) - 1):
        x1, y1 = airport_coords[path[i]]
        x2, y2 = airport_coords[path[i+1]]
        canvas.create_line(x1, y1, x2, y2, width=3, fill="#0066CC", tags="pathline")

def reset_map():
    canvas.delete("pathline")
    result_text.set("")

# =============================
#  BUTTONS AND RESULT LABEL
# =============================
btn_frame = tk.Frame(root, bg="#E8F1FF")
btn_frame.pack()

tk.Button(btn_frame, text="Find Best Flight Path", font=("Arial", 11, "bold"),
          bg="#0066CC", fg="white", command=find_route).grid(row=0, column=0, padx=10, pady=5)

tk.Button(btn_frame, text="Reset", font=("Arial", 11, "bold"),
          bg="#CC0000", fg="white", command=reset_map).grid(row=0, column=1, padx=10, pady=5)

result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, font=("Arial", 12, "bold"),
         bg="#E8F1FF", fg="#003366", justify="center").pack(pady=10)

# =============================
#  START GUI LOOP
# =============================
root.mainloop()
