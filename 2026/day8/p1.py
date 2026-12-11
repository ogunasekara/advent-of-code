def read_params(filename):
    with open(filename, "r") as file:
        seed = file.readline().strip().split(": ")[1]
        start = int(file.readline().strip().split(": ")[1])
        length = int(file.readline().strip().split(": ")[1])
        return seed, start, length

def main():
    filename = "./p1-input.txt"
    seed, start, length = read_params(filename)
    seed = list(seed)
    counter = 1

    while len(seed) < start + length:
        seed_addition = seed[counter-1:2 * counter - 1]
        seed_addition.reverse()
        seed.extend(seed_addition)
        counter += 1

    print("".join(seed[start - 1: start - 1 + length]))

if __name__ == '__main__':
    main()