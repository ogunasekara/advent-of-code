filename = "./p1-input.txt"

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

    def travel_to(self, position):
        cur_position_index = self.location_position_index[self.cur_location]
        new_position_index = self.location_position_index[position]

        diff = new_position_index - cur_position_index

        if new_position_index > cur_position_index:
            self.distance_traveled += diff
        else:
            self.distance_traveled += 6 + diff

        self.cur_location = position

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

    robot.run_program()
    print(robot.get_distance())

if __name__ == '__main__':
    main()