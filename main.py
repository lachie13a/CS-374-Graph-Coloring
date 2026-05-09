import ast
import pandas
import networkx
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# config
dayStartTime = 8 # earliest time a class starts
buffer_mins = 10 # minimum time between each section start time

# create inital conflict graph
conflictGraph = networkx.Graph()

# import all data using pandas
students_dataframe = pandas.read_csv("students.csv", converters={
    'Sections': lambda x: ast.literal_eval(x.replace('{', '[').replace('}', ']'))
})
sections_dataframe = pandas.read_csv("sections.csv")

# add all sections to the graph
all_sections = sections_dataframe['SectionId'].unique()
conflictGraph.add_nodes_from(all_sections)

# create an edge (conflict) is two or more students are enrolled the same section
for _, row in students_dataframe.iterrows():
        sections = row['Sections']

        for i in range(len(sections)):
            for j in range(i + 1, len(sections)):
                conflictGraph.add_edge(sections[i], sections[j])

# create the color list
colors = {node: -1 for node in conflictGraph.nodes()}

# color by largest first, that way it's not accommodating for small sections first
nodes_sorted = sorted(conflictGraph.nodes(), key=lambda x: conflictGraph.degree(x), reverse=True)
colors[nodes_sorted[0]] = 0

for node in nodes_sorted[1:]:
    # Create a set of colors used by neighbors
    neighbor_colors = set()
    for neighbor in conflictGraph.neighbors(node):
        if colors[neighbor] != -1:
            neighbor_colors.add(colors[neighbor])

    # Find the first available color not in neighbor_colors
    current_color = 0
    while current_color in neighbor_colors:
        current_color += 1

    # Assign the found color
    colors[node] = current_color

# visualize the graph original conflict graph
node_colors = [colors[node] for node in conflictGraph.nodes()]
plt.figure(figsize=(10, 8))
pos = networkx.spring_layout(conflictGraph, seed=67)

networkx.draw(
    conflictGraph, 
    pos, 
    with_labels=True, 
    node_color=node_colors, 
    cmap=plt.cm.rainbow,
    edge_color='silver', 
    node_size=1000,
    font_size=10,
    font_weight='bold'
)

plt.title("Section Conflict Graph (Colored by Time Slot)")
plt.show()

# Next create a linear graph of all the sections that are grouped by color
duration_map = dict(zip(sections_dataframe['SectionId'], sections_dataframe['Time']))

# create a plot
fig, ax = plt.subplots(figsize=(12, 6))
cmap = plt.cm.rainbow
norm = plt.Normalize(vmin=min(colors.values()), vmax=max(colors.values()))

# Each color starts only after the longest section of the previous color finishes
slot_starts = {}
current_time_accumulator = 0
unique_slots = sorted(list(set(colors.values())))

for slot in unique_slots:
    slot_starts[slot] = current_time_accumulator
    # Find all sections in this slot and get the max duration
    sections_in_slot = [n for n, c in colors.items() if c == slot]
    max_duration = max([duration_map[n] for n in sections_in_slot])
    # Move the start time for the NEXT slot
    current_time_accumulator += max_duration + buffer_mins

# draw the bars
for slot in unique_slots:
    sections_in_slot = [n for n, c in colors.items() if c == slot]
    start_min = slot_starts[slot]
    
    for i, section in enumerate(sections_in_slot):
        duration = duration_map[section]
        color_rgb = cmap(norm(slot))
        
        rect = patches.Rectangle(
            (start_min, i - 0.4), duration, 0.8, 
            facecolor=color_rgb, edgecolor='black', alpha=0.8
        )
        ax.add_patch(rect)
        
        # Label with SectionId
        ax.text(
            start_min + (duration/2), i, 
            f"{section}", 
            ha='center', va='center', fontweight='bold', fontsize=9
        )

ax.set_xlim(0, current_time_accumulator)
max_parallel = max([len([n for n, c in colors.items() if c == s]) for s in unique_slots])
ax.set_ylim(-1, max_parallel)
ticks = [slot_starts[s] for s in unique_slots]
tick_labels = [f"{dayStartTime + (t // 60)}:{t % 60:02d}" for t in ticks]
ax.set_xticks(ticks)
ax.set_xticklabels(tick_labels)

ax.set_xlabel("Time")
ax.set_ylabel("Parallel Rooms")
ax.set_title("Conflict-Free Timeline")
ax.grid(axis='x', linestyle='--', alpha=0.3)

plt.tight_layout()
plt.show()

classrooms_required = max_parallel

print(f"--- Scheduling Statistics ---")
print(f"Total Time Slots Required: {len(unique_slots)}")
print(f"Individual Classrooms Required: {classrooms_required}")