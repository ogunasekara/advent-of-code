# pattern checker
# - find_shortest_repeatable
# - check_offset_instructions(cur_ind, pattern_len)

class BarcodeChecker:
    def __init__(self, barcode):
        self.barcode = barcode

    # finds the shortest repeatable pattern that satisfies the barcode
    def find_compressed(self) -> str:
        # iterate through lengths 1 to len(barcode) and try repeating them throughout entire pattern
        for l in range(1, len(self.barcode)):
            cur_pattern = self.barcode[:l]
            is_valid = True
            for i in range(len(cur_pattern)):
                if not self.check_offset_instructions(i, l):
                    is_valid = False
                    break
            if is_valid:
                return cur_pattern

        return self.barcode

    def check_offset_instructions(self, barcode_ind, pattern_len):
        cur_instruction = self.barcode[barcode_ind]
        cur_ind = barcode_ind + pattern_len

        while cur_ind < len(self.barcode):

            if self.equal_instruction(cur_instruction, self.barcode[cur_ind]):
                if cur_instruction == "?" and self.barcode[cur_ind] != "?":
                    cur_instruction = self.barcode[cur_ind]
            else:
                return False
                
            cur_ind += pattern_len

        return True

    # returns 
    def equal_instruction(self, base_instruction, new_instruction):
        if base_instruction == "?" or new_instruction == "?":
            return True
        
        return base_instruction == new_instruction

def read_barcodes(filename):
    barcodes = []
    with open(filename, "r") as file:
        for line in file:
            barcodes.append(line.strip())
    return barcodes

def main():
    filename = "./p1-input.txt"
    
    barcodes = read_barcodes(filename)
    res = 0

    for barcode in barcodes:
        barcode_checker = BarcodeChecker(barcode)
        res += len(barcode_checker.find_compressed())

    print(res)

if __name__ == '__main__':
    main()