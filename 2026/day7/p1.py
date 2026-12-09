instructions = {}
locations = {}

def find_location(id):
    global instructions
    global locations

    # print(id)
    
    if id in locations:
        return locations[id]

    if id not in instructions:
        print(id, " not in instructions")
        return None

    # print(id, instructions[id])

    if instructions[id][0] == "at":
        loc = instructions[id][1]
        locations[id] = loc
        return loc
    elif instructions[id][0] == "between":
        id1, id2 = instructions[id][1:]
        loc1 = find_location(id1)
        loc2 = find_location(id2)
        loc = (int((loc1[0] + loc2[0]) / 2), int((loc1[1] + loc2[1]) / 2))
        locations[id] = loc
        return loc
    elif instructions[id][0] == "offset":
        id1, offset = instructions[id][1:]
        loc1 = find_location(id1)
        loc = (int(loc1[0] + offset[0]), int(loc1[1] + offset[1]))
        locations[id] = loc
        return loc

def read_instructions(filename):
    instructions = {}
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if "is between" in line:
                id = line.split(" is between ")[0]
                id1 = line.split(" is between ")[1].split(" and ")[0]
                id2 = line.split(" is between ")[1].split(" and ")[1]
                instructions[id] = ("between", id1, id2)
            elif "is at" in line:
                id = line.split(" is at ")[0]
                pos = line.split(" is at ")[1].split(",")
                instructions[id] = ("at", (int(pos[0]), int(pos[1])))
            elif "from" in line:
                id = line.split(" is ")[0]
                dist = line.split(" is ")[1].split(" from ")[0].split(",")
                id1 = line.split(" from ")[1]
                instructions[id] = ("offset", id1, (int(dist[0]), int(dist[1])))
    return instructions

def main():
    global instructions
    
    filename = "./p1-input.txt"
    instructions = read_instructions(filename)

    print("instructions", instructions)
    print(find_location("SHOVEL"))
    
if __name__ == '__main__':
    main()