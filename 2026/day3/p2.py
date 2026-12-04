filename = "./p1-input.txt"

class Forest:
    def __init__(self, filename):
        self.map = self.read_map(filename)

    def count_grid_aligned_squares(self):
        map_rows = len(self.map)
        map_cols = len(self.map[0])
        
        res = 0
        for r in range(map_rows):
            for c in range(map_cols):
                row_diff = map_rows - r
                col_diff = map_cols - c
                
                for size in range(1, min(row_diff, col_diff)):
                    for offset in range(size):
                        if self.is_grid_aligned_square_with_offset(r, c, size, offset):
                            res += 1

        return res

    def is_grid_aligned_square_with_offset(self, r1, c1, size, offset):
        # check boundaries
        if r1 < 0 or r1 + size >= len(self.map):
            return False

        if c1 < 0 or c1 + size >= len(self.map[0]):
            return False
        
        p1 = (r1, c1 + offset)
        p2 = (r1 + size - offset, c1)
        p3 = (r1 + offset, c1 + size)
        p4 = (r1 + size, c1 + size - offset)

        return self.map[p1[0]][p1[1]] == "#" and \
               self.map[p2[0]][p2[1]] == "#" and \
               self.map[p3[0]][p3[1]] == "#" and \
               self.map[p4[0]][p4[1]] == "#"

    def read_map(self, filename):
        grid = []
        with open(filename, "r") as file:
            for line in file:
                grid.append(line.strip())
        return grid

def main():
    forest = Forest(filename)
    print(forest.count_grid_aligned_squares())

if __name__ == '__main__':
    main()