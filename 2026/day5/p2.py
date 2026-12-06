class MicrowaveButton:
    def __init__(self):
        pass

    def execute(self, state):
        return state

class MicrowaveAppendButton(MicrowaveButton):
    def __init__(self, val):
        self.val = val
        super().__init__()

    def execute(self, state):
        # check if already 4 digits
        new_val = 10 * state + self.val
        if new_val // 10000 >= 1:
            return state
        else:
            return new_val

    def __repr__(self):
        return f"A{self.val}"

class MicrowaveMultiplyButton(MicrowaveButton):
    def __init__(self, val):
        self.val = val
        super().__init__()

    def execute(self, state):
        new_val = state * self.val
        if new_val // 10000 >= 1:
            return state
        else:
            return new_val

    def __repr__(self):
        return f"*{self.val}"

class MicrowaveDivideButton(MicrowaveButton):
    def __init__(self, val):
        self.val = val
        super().__init__()

    def execute(self, state):
        return state // self.val 

    def __repr__(self):
        return f"/{self.val}"

class MicrowaveReplaceButton(MicrowaveButton):
    def __init__(self, old_val, new_val):
        self.old_val = old_val
        self.new_val = new_val
        super().__init__()

    def execute(self, state):
        return int(str(state).replace(str(self.old_val), str(self.new_val)))

    def __repr__(self):
        return f"{self.old_val} -> {self.new_val}"

class MicrowaveOctalButton(MicrowaveButton):
    def __init__(self):
        super().__init__()

    def execute(self, state):
        octal_str = f"{state:o}"
        new_val = int(octal_str)

        if new_val // 10000 >= 1:
            return state
        else:
            return new_val

    def __repr__(self):
        return f"OCT"

class MicrowaveBackspaceButton(MicrowaveButton):
    def __init__(self):
        super().__init__()

    def execute(self, state):
        return state // 10

    def __repr__(self):
        return f"BKSP"

class MicrowaveButtonBuilder:
    def set_pattern(self, button_pattern):
        self.button_pattern = button_pattern

    def build_button(self):
        if len(self.button_pattern) < 2: 
            return None
        if self.button_pattern[0] != "[" or self.button_pattern[-1] != "]":
            return None

        if "*" in self.button_pattern:
            val = int(self.button_pattern[2:-1])
            return MicrowaveMultiplyButton(val)
        elif "/" in self.button_pattern:
            val = int(self.button_pattern[2:-1])
            return MicrowaveDivideButton(val)
        elif "->" in self.button_pattern:
            val1, val2 = self.button_pattern[1:-1].split("->")
            return MicrowaveReplaceButton(int(val1), int(val2))
        elif self.button_pattern == "[oct]":
            return MicrowaveOctalButton()
        elif self.button_pattern == "[bksp]":
            return MicrowaveBackspaceButton()
        elif str(int(self.button_pattern[1:-1])) == self.button_pattern[1:-1]:
            val = int(self.button_pattern[1:-1])
            return MicrowaveAppendButton(val)
        else:
            return None

class Microwave:
    def __init__(self, buttons):
        self.buttons = buttons

    def run_sequence(self, button_sequence):
        state = 0
        for button in button_sequence:
            state = button.execute(state)
        return state

    def find_distinct_in_n_steps(self, n):
        distinct_vals = set()
        distinct_vals.add(0)

        for i in range(n):
            new_distinct_vals = set()
            for val in distinct_vals:
                for button in self.button:
                    new_distinct_vals.add(button.execute(val))
            distinct_vals = new_distinct_vals
        
        return distinct_vals

    def find_all_possible_distinct(self):
        distinct_vals = set()
        distinct_vals.add(0)

        while True:
            new_distinct_vals = set()
            for val in distinct_vals:
                for button in self.buttons:
                    new_distinct_vals.add(button.execute(val))
            if len(new_distinct_vals) == len(distinct_vals):
                return new_distinct_vals
            else:
                distinct_vals = new_distinct_vals

def read_button_patterns(filename):
    button_patterns = []
    with open(filename, "r") as file:
        button_patterns = file.readline().strip().split()
    return button_patterns

def main():
    filename = "./p1-input.txt"

    button_patterns = read_button_patterns(filename)

    buttons = []
    button_builder = MicrowaveButtonBuilder()

    for button_pattern in button_patterns:
        button_builder.set_pattern(button_pattern)
        buttons.append(button_builder.build_button())

    microwave = Microwave(buttons)
    print(sum(list(microwave.find_all_possible_distinct())))

if __name__ == '__main__':
    main()
