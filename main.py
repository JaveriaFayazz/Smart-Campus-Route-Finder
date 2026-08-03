# main.py

from astar import astar
from campus_map import campus_graph

print("\n========== SMART CAMPUS ROUTE FINDER ==========\n")

print("Available Locations:\n")

for place in campus_graph.keys():
    print("-", place)

print()

start = input("Enter Starting Location: ")
goal = input("Enter Destination: ")

# Validate input
if start not in campus_graph:
    print("\nInvalid Starting Location!")
    exit()

if goal not in campus_graph:
    print("\nInvalid Destination!")
    exit()

path, distance = astar(start, goal)

if path:

    print("\nShortest Path Found:\n")

    print(" -> ".join(path))

    print("\nTotal Distance:", distance, "km")

else:

    print("\nNo Path Exists!")