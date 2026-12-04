filename = "./p1-input.txt"

class CountHash:
    def __init__(self):
        self.hash = {}

    def increment(self, key):
        self.hash[key] = self.hash.get(key, 0) + 1

    def decrement(self, key):
        if key not in self.hash:
            return

        self.hash[key] -= 1

        if self.hash[key] == 0:
            del self.hash[key]

    def is_empty(self):
        return self.hash == {}

    def keys(self):
        return self.hash.keys()

    def remove_key(self, key):
        del self.hash[key]

    def get_count(self, key):
        return self.hash[key]


class Robot:
    def __init__(self, filename):
        self.program = self.read_program(filename)
        self.cur_location = "r"
        self.location_position_index = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
        }
        self.distance_traveled = 0

    def run_program(self):
        for position in self.program:
            self.travel_to(position)

    # part 1 mehods
    def distance_between_locations(self, cur_location, new_location):
        cur_position_index = self.location_position_index[cur_location]
        new_position_index = self.location_position_index[new_location]

        diff = new_position_index - cur_position_index
        
        if new_position_index > cur_position_index:
            return diff
        else:
            return 6 + diff

    def travel_to(self, position):
        self.distance_traveled += self.distance_between_locations(self.cur_location, position)
        self.cur_location = position

    # part 2 methods
    def get_max_possible_distance(self):
        # create location/count hash
        location_count_hash = CountHash()
        for location in self.program:
            location_count_hash.increment(location)

        cur_loc = "r"
        max_dist = 0

        while not location_count_hash.is_empty():
            max_pair = None # store dist/key pair to keep track of which key is furthest

            # find max pair
            for key in location_count_hash.keys():
                dist = self.distance_between_locations(cur_loc, key)
                if not max_pair or dist > max_pair[0]:
                    max_pair = (dist, key)

            dist, cur_loc = max_pair

            max_dist += dist + 6 * (location_count_hash.get_count(cur_loc) - 1)
            location_count_hash.remove_key(cur_loc)

        return max_dist        

    def get_distance(self):
        return self.distance_traveled

    def read_program(self, filename):
        program = ""
        with open(filename, "r") as file:
            program = file.readline().strip()
        return program

def main():
    robot = Robot(filename)
    print(robot.program)

    # robot.run_program()
    # print(robot.get_distance())

    print(robot.get_max_possible_distance())

if __name__ == '__main__':
    main()