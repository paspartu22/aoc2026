import os
from turtle import pos
dirs = [[1,0],[0,1],[-1,0],[0,-1]]
connections = {'|':[dirs[1],dirs[3]],
               '-':[dirs[0],dirs[2]],
               'F':[dirs[0],dirs[1]],
               '7':[dirs[1],dirs[2]],
               'J':[dirs[2],dirs[3]],
               'L':[dirs[0],dirs[3]],
               '#':[],
               '.':[dirs[0],dirs[1],dirs[2],dirs[3]]}

def count_cost_of_pcb(pcb):
    letter_cost = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13, '.':0, '#':0}
    result = 0
    for (x,y),letter in pcb.items():
        result += letter_cost[letter] * ((y+1) + (x * 1000))
    return result 

def print_map(pcb, size_x, size_y, possible_letters = {}):
    for y in range(size_y):
        line = ""
        for x in range(size_x):
            if (x,y) in possible_letters and len(possible_letters[(x,y)]) > 0:
                line += len(possible_letters)
            elif (x,y) in pcb:
                line += pcb[(x,y)]
            else:
                line += '#'
        print(line)
    print('====')

def check_reverse_direction(pcb, x, y, dir):
    new_x = x + dir[0]
    new_y = y + dir[1]
    if ((new_x, new_y) in pcb and
        [dir[0]*-1, dir[1]*-1] in pcb[(new_x, new_y)]):
        
        if pcb[(new_x, new_y)] != [dirs[0],dirs[1],dirs[2],dirs[3]]:
            return 'must'
        return 'possible'
    return 'no'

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

def get_possible_dirs_p2(pcb, x, y):
    must_direction = []
    possible_direction = []
    for d in dirs:
        
        check_result = check_reverse_direction(pcb, x, y, d)
        if check_result == 'must':
            must_direction.append(d)
            possible_direction.append(d)
        elif check_result == 'possible':
            possible_direction.append(d)

    if len(must_direction) == 2:
        for letter, directions in connections.items():
            if letter != '#' and letter != '.' and must_direction[0] in directions and must_direction[1] in directions:
                return [letter]

    output_letters = []
    if len(possible_direction) >= 2:
        for letter, directions in connections.items():
            if letter != '#' and letter != '.' and directions[0] in possible_direction and directions[1] in possible_direction:
                output_letters.append(letter)
    return output_letters
    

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
        return count_cost_of_pcb(pcb_letters)
    
# # def add_to_holes(holes, point_to_holes, x, y):
#     for d in dirs:
#         new_x = x+d[0]
#         new_y = y+d[1]
        
#         if (new_x, new_y) in point_to_holes:
#             hole_num = point_to_holes[(new_x, new_y)]
#             holes[point_to_holes[hole_num]].append((x, y))
#         else:
#             hole_num = len(holes) + 1
#             holes.append([(x,y)])
#         point_to_holes(x,y) = hole_num
def print_visited(graph, visited, size_x, size_y):
    for y in range(size_y):
        line = ""
        for x in range(size_x):
            if (x,y) in visited:
                line += '*'
            elif (x,y) in graph:
                line += str(len(graph[(x,y)]))
            else:
                line += '#'

        print(line)
    print('====')

def find_path(graph, size_x, size_y):
    visited = [(0,0)]
    path = {(0,0):0}
    while len(visited) != len(graph):
        cur_x, cur_y= visited[-1]
        current_dir = path[(cur_x, cur_y)]
        if current_dir == 4:
            visited.pop()
            path[visited[-1]] += 1
            continue   
        new_point = (cur_x + dirs[current_dir][0],cur_y+dirs[current_dir][1])
        rev_dir = [dirs[current_dir][0]*-1,dirs[current_dir][1]*-1]
        if (new_point in graph and
            dirs[current_dir] in graph[(cur_x, cur_y)] and
            new_point not in visited and
            rev_dir in graph[new_point]):
            visited.append(new_point)
            path[new_point] = 0
        else:
            path[cur_x,cur_y] += 1
        # print_visited(graph, visited, size_x, size_y)
    return visited       

from collections import defaultdict
def solve_part_2(filename):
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
        possible_points = {}
        for c, item in pcb_letters.items():
            possible_points[c] = [item]
        while(len(new_points) > 0):
            new_points = []
            for y in range(size[1]):
                for x in range(size[0]):
                    if pcb_letters[(x,y)] == '.':
                        possible_letters = get_possible_dirs_p2(pcb, x, y)
                        if len(possible_letters) == 1:
                            new_points.append((x,y))
                            pcb_letters[(x,y)] = possible_letters[0]
                            pcb[(x,y)] = connections[possible_letters[0]]
                        possible_points[(x,y)] = possible_letters

        graph = defaultdict(list)
        for (x,y), letters in possible_points.items():
            for let in letters:
                for d in connections[let]:
                    if (x,y) not in graph or d not in graph[(x,y)]:
                        graph[(x,y)].append(d)

        print_map(pcb_letters, size[0], size[1])
                
        print_visited(graph, [], size[0], size[1])
        path = find_path(graph, size[0], size[1])
        
        whole_map = {(0,0):'F'}
        for i in range(1,len(path)):
            dir_1 = [path[i-1][0] - path[i][0], path[i-1][1] - path[i][1]]
            dir_2 = [path[(i+1)%len(path)][0] - path[i][0], path[(i+1)%len(path)][1] - path[i][1]]
            for letter, dirs in connections.items():
                if dir_1 in dirs and dir_2 in dirs:
                    whole_map[path[i]] = letter
                    break

        
        print_map(whole_map, size[0], size[1])
        return count_cost_of_pcb(whole_map)


def test(func, file, answer):
    if answer == func(file):
        print(f'{file} OK')
    else:
        print(f'{file} ERROR')

def main():

    # test(solve_part_1, 'test.txt', 290521)
    # test(solve_part_1, 'test2.txt', 50104)
    # test(solve_part_1, 'test3.txt', 1853455)
    # print (f"part 1 answer {solve_part_1('data.txt')}")
    
    test(solve_part_2, 'test.txt', 662985)
    test(solve_part_2, 'test3.txt', 2663193)
    # test(solve_part_2, 'test.txt', 290521)
    # test(solve_part_2, 'test2.txt', 50104)
    print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()