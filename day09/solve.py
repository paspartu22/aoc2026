import os
dirs = [[1,0],[0,1],[-1,0],[0,-1]]
connections = {'|':[dirs[1],dirs[3]],
               '-':[dirs[0],dirs[2]],
               'F':[dirs[0],dirs[1]],
               '7':[dirs[1],dirs[2]],
               'J':[dirs[2],dirs[3]],
               'L':[dirs[0],dirs[3]],
               '#':[],
               '.':[dirs[0],dirs[1],dirs[2],dirs[3]]}


def count_cos_of_pcb(pcb):
    letter_cost = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13, '.':0, '#':0}
    result = 0
    for (x,y),letter in pcb.items():
        result += letter_cost[letter] * ((y+1) + (x * 1000))
    return result 
def print_map(pcb, size_x, size_y):
    for y in range(size_y):
        line = ""
        for x in range(size_x):
            line += pcb[(x,y)]
            
        print(line)
    print('====')

def get_possible_dirs(pcb, x, y):
    output_dirs = []
    output_dirs_with_point = []
    global dirs
    for dir in dirs:
        new_x = x + dir[0]
        new_y = y + dir[1]
        if ((new_x, new_y) in pcb and
            [dir[0]*-1, dir[1]*-1] in pcb[(new_x, new_y)]):
            output_dirs_with_point.append(dir)
            if pcb[(new_x, new_y)] != [dirs[0],dirs[1],dirs[2],dirs[3]]:
                output_dirs.append(dir)
    if len(output_dirs) == 2:
        for letter, directions in connections.items():
            if letter != '#' and letter != '.' and output_dirs[0] in directions and output_dirs[1] in directions:
                return letter
    if len(output_dirs_with_point) == 2:
        for letter, directions in connections.items():
            if letter != '#' and letter != '.' and output_dirs_with_point[0] in directions and output_dirs_with_point[1] in directions:
                return letter
    
    return '.'

def solve_part_1(filename):
    with open(filename, 'r') as file:
        pcb_letters = {}
        pcb = {}
        size = [0,0]
        for y, line in enumerate(file.read().splitlines()):
            size[1] += 1
            size[0] = len(line)
            for x, item in enumerate(line):

                pcb_letters[(x,y)] = item
                pcb[(x,y)] = connections[item]
        # print_map(pcb_letters, size[0], size[1])
        additional_points = {}
        new_points = [['start']]
        while(len(new_points) > 0):
            new_points = []
            for y in range(size[1]):
                for x in range(size[0]):
                    if pcb_letters[(x,y)] == '.':
                        possible_dirs = get_possible_dirs(pcb, x, y)
                        if possible_dirs != '.':
                            new_points.append((x,y))
                            pcb_letters[(x,y)] = possible_dirs
                            pcb[(x,y)] = connections[possible_dirs]
            # print_map(pcb_letters, size[0], size[1])
        return count_cos_of_pcb(pcb_letters)
    

def solve_part_2(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    pass

def test(func, file, answer):
    if answer == func(file):
        print(f'{file} OK')
    else:
        print(f'{file} ERROR')

def main():

    test(solve_part_1, 'test.txt', 290521)
    test(solve_part_1, 'test2.txt', 50104)
    test(solve_part_1, 'test3.txt', 1853455)
    print (f"part 1 answer {solve_part_1('data.txt')}")
    
    test(solve_part_2, 'test.txt', 662985)
    test(solve_part_2, 'test3.txt', 2663193)
    
    # part2_test = solve_part_2('test.txt')
    # if (part2_test == part2_answer):
    #     print (f"part 2 test solved")
    # else: 
    #     print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
    #     return

    # print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()