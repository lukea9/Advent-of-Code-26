from Utils.input_manager import getInput
import part1 
f = getInput(__file__, "input")

waypoint_order = "roygbv"
waypoints_left = {}
for x in f[0]:
    try:
        waypoints_left[x] += 1
    except:
        waypoints_left[x] = 1
for x in waypoint_order:
    if not x in waypoints_left:
        waypoints_left[x] = 0
try:
    waypoints_left["r"] -= 1
except:
    pass
print(waypoints_left)
def find_best_waypoint(curr):
    for x in range(6,0,-1):
        index = waypoint_order.find(curr)+x
        if index > 5: index -= 6
        if waypoints_left[waypoint_order[index]] > 0: # checks if there are any of that waypoint for that distance
            waypoints_left[waypoint_order[index]] -= 1 # if so then take away one
            return waypoint_order[index] # and return the waypoint
        # check if there is a waypoint at order - x (+6)
new_input = "r"
for x in range(0, len(f[0])-1):
    new_input = new_input + find_best_waypoint(new_input[len(new_input)-1])
print(new_input)
part1.findTotalDistance(new_input)

