from Utils.input_manager import getInput
f = getInput(__file__, "test")

def findTotalDistance(text):
    waypoint_order = "roygbv"
    total_distance = 0
    def findDistance(curr, next_val):
        start_index = waypoint_order.find(curr)
        end_index = waypoint_order.find(next_val)
        if start_index >= end_index:
            return (6-start_index) + end_index
        else:
            return end_index - start_index
    for index, char in enumerate(text):
        if index == 0:
            distance = findDistance("r", char)
            #print("r"+", "+char+":")
        else:
            distance = findDistance(text[index-1], char)
            #print(text[0][index-1]+", "+char+":")
        #print(distance)
        total_distance += distance
    print(total_distance)

findTotalDistance(f[0])