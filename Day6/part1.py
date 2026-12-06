from Utils.input_manager import getInput
import math
f = getInput(__file__, "input")

class Grid():
    def __init__(self):
        self.nodes = {}
        self.edge_length = None

class Node():
    def __init__(self, value):
        self.value = value
        self.connections = set()

def extract_connections(input_list):
    #print(f"input_list: {input_list}")
    connection_list = []
    for row in input_list:
        #print(f"row: {row}")
        separated_row = row.split("-")
        node = separated_row[0]
        connected_nodes = separated_row[1].split(",")
        connection_list.append([node, connected_nodes])
    return connection_list

def create_grid(input_list):
    light_grid = Grid()
    connection_list = extract_connections(input_list)
    for node_id, connection_ids in connection_list:
        node = light_grid.nodes.get(node_id, Node(node_id))
        for connected_node_id in connection_ids:
            connected_node = light_grid.nodes.get(connected_node_id, Node(connected_node_id))
            node.connections.add(connected_node)
            connected_node.connections.add(node)
            light_grid.nodes[node_id] = node
            light_grid.nodes[connected_node_id] = connected_node
    return light_grid

def find_next_node(visited, previous, current):
    for potential_node in current.connections: # loop through all neighbours of current node
        if potential_node is previous: continue # except the node we just came from
        valid = True
        for adjacent_node in potential_node.connections: # loop through all adjacent nodes to the node we are testing
            if adjacent_node is current: continue # except the current node
            for adjacent_node_neighbour in adjacent_node.connections: # loop through all neighbours to the adjacent nodes
                if adjacent_node_neighbour in visited: # if any of the adjacent node's neighbour's connections form a cycle, then its invalid
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return potential_node # if the node was not filtered, then return it as the next node to be traversed

def find_grid_centre(grid):
    grid.edge_length = int(math.sqrt(len(grid.nodes)))
    if grid.edge_length == 1:
        return next(iter(grid.nodes.values()))
    if not grid.edge_length % 2:
        return None
    visited = []
    current_node = next((node for node in grid.nodes.values() if len(node.connections) == 2), None) # identify a corner
    visited.append(current_node)
    for _ in range(grid.edge_length-1):
        current_node = next((node for node in current_node.connections if len(node.connections) == 3 and node not in visited), None) # travel along an edge from corner
        visited.append(current_node)
    edge_midpoint = visited[grid.edge_length//2] # jump to midpoint of edge
    previous_node = edge_midpoint
    current_node = next((node for node in previous_node.connections if len(node.connections) == 4), None) # choose the inward node from midpoint
    visited.append(current_node)
    for _ in range((grid.edge_length//2)-1):
        temp = current_node
        current_node = find_next_node(visited, previous_node, current_node)
        visited.append(current_node)
        previous_node = temp
    return current_node

if __name__ == "__main__":
    light_grid = create_grid(f)
    centre_node = find_grid_centre(light_grid)
    print(f"The centre node is {centre_node.value}")

# find centre logic:
# start at corner
# go along edge (valency of 3) until you reach another corner (valency 2) and add each node to a visited list
# backtrack halfway to midpoint of edge
# take the only node that hasn't already been visited
# from there test one of the 3 other nodes (node X)
# if one of node X's neighbours is a neighbour of a node you have visited, or a node you have visited, then its invalid
# test all the nodes until you find one that is valid
# travel to that new node and add it to visited
# repeat sqrt(grid_size)//2 times until you arrive at centre