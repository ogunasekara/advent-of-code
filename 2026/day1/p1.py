filename = './p1-input.txt'

def read_lines():
    lines = []
    with open(filename, "r") as file:
        lines.extend(file.readlines())
    return lines

def main():
    lines = read_lines()

    # create number/count hash table
    num_count_hash = {}
    for line in lines:
        id = int(line.strip())
        num_count_hash[id] = num_count_hash.get(id, 0) + 1

    # create count/number tuple list
    count_number_list = []
    for key in num_count_hash:
        count_number_list.append((num_count_hash[key], key))

    count_number_list.sort(reverse=True)

    # get top three
    res = 1
    for i in range(3):
        res = res * count_number_list[i][1]

    print(res)

if __name__ == '__main__':
    main()