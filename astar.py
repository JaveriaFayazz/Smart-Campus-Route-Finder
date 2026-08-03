# astar.py

from campus_map import campus_graph, heuristic


def astar(start, goal):

    # Nodes to be explored
    open_list = [start]

    # Explored nodes
    closed_list = []

    # Actual cost from start
    g_cost = {start: 0}

    # Store parent of each node
    parent = {start: None}

    while open_list:

        # Choose node with minimum f(n)=g(n)+h(n)
        current = min(
            open_list,
            key=lambda node: g_cost[node] + heuristic[node]
        )

        # Goal found
        if current == goal:

            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            return path, g_cost[goal]

        # Move current node to closed list
        open_list.remove(current)
        closed_list.append(current)

        # Explore neighbours
        for neighbor, distance in campus_graph[current].items():

            new_cost = g_cost[current] + distance

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:

                g_cost[neighbor] = new_cost
                parent[neighbor] = current

                if neighbor not in open_list and neighbor not in closed_list:
                    open_list.append(neighbor)

    # No path found
    return None, float("inf")