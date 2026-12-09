class Instruction:
    def __init__(self):
        pass

    def get_params(self):
        return None

    def can_execute(self):
        return False

    def execute(self):
        return (0, 0)

class IsAtLocationInstruction(Instruction):
    def __init__(self, location):
        self.location = location

    def get_params(self):
        return self.location

    def can_execute(self):
        return True

    def execute(self):
        return self.location

class DistanceFromLocationInstruction(Instruction):
    def __init__(self, location = None, distance = None):
        self.location = location
        self.distance = distance

    def get_params(self):
        return self.location, self.distance

    def can_execute(self):
        return self.location != None and self.distance != None

    def execute(self):
        return (self.location[0] + self.distance[0], self.location[1] + self.distance[1])

class BetweenLocationsInstructions(Instruction):
    def __init__(self, location1 = None, location2 = None):
        self.location1 = location1
        self.location2 = location2

    def get_params(self):
        return self.location1, self.location2

    def can_execute(self):
        return self.location1 != None and self.location2 != None

    def execute(self):
        x = (self.location1[0] + self.location2[0])/2
        y = (self.location1[1] + self.location2[1])/2
        return (x, y)

class LocationParser:
    def __init__(self, instructions):
        self.locations = {}
        self.unresolved_instructions = []

        self.parse_instructions(instructions)

    def parse_instructions(self, instructions):
        for instruction in instructions:
            self.parse_instruction(instruction)
        self.resolve_unresolved()

    def parse_instruction(self, instruction):        
        if "is at" in instruction:
            id = instruction.split(" is at ")[0]
            coords = instruction.split(" is at ")[1].split(",")
            location = (int(coords[0]), int(coords[1]))
            self.locations[id] = IsAtLocationInstruction(location).execute()
        elif "is between" in instruction:
            id = instruction.split(" is between ")[0]
            locations = instruction.split(" is between ")[1].split(" and ")
            location1 = self.find_location(locations[0])
            location2 = self.find_location(locations[1])
            if not location1 or not location2:
                self.unresolved_instructions.append(instruction)
            else:
                self.locations[id] = BetweenLocationsInstructions(location1, location2).execute()
        else:
            id = instruction.split(" is ")[0]
            distances = instruction.split(" is ")[1].split(" from ")[0].split(",")
            distance = (int(distances[0]), int(distances[1]))
            location = self.find_location(instruction.split(" from ")[1])
            if not location:
                self.unresolved_instructions.append(instruction)
            else:
                self.locations[id] = DistanceFromLocationInstruction(location, distance).execute()

    def resolve_unresolved(self):
        cur_len = -1
        while len(self.unresolved_instructions) != cur_len:
            instruction = self.unresolved_instructions.pop(0)
            self.parse_instruction(instruction)
            cur_len = len(self.unresolved_instructions)

    def find_location(self, id):
        if id in self.locations:
            return self.locations[id]
        else:
            # check in unresolved
            for unresolved_instruction in self.unresolved_instructions:
                if id in unresolved_instruction:
                    self.resolve_unresolved()
            return None

def read_instructions(filename):
    instructions = []
    with open(filename, "r") as file:
        for line in file:
            instructions.append(line.strip())
    return instructions

def main():
    filename = "./p1-input.txt"
    instructions = read_instructions(filename)
    parser = LocationParser(instructions)
    print(parser.locations)
    print(parser.find_location("SHOVEL"))
    print(parser.find_location("SHOVEL"))

if __name__ == '__main__':
    main()