import os
from collections import defaultdict
from pprint import pprint

dirs = [[1, 0], [0, 1], [-1, 0], [0, -1]]

def print_map(map, size):
    for y in range(size):
        line = ""
        for x in range(size):
            if (x,y) in map:
                line += str(map[x, y])
            else:
                line += '.'
        print(line)
    print('===')

def calc_dist(p1, p2, d):
    return (p2[0] - p1[0] == d[0] and p2[1] - p1[1] == d[1])

def find_orientation(beacons, target, answer, size):
    delta = [[target[1][0] - target[0][0], target[1][1] - target[0][1]], 
             [target[2][0] - target[0][0], target[2][1] - target[0][1]]]

    for i in range (4):
        answer = (size- answer[1], answer[0])
        for b in range(len(beacons)):
            beacons[b] = (size - beacons[b][1], beacons[b][0])
        if calc_dist(beacons[0], beacons[1], delta[0]) and  calc_dist(beacons[0], beacons[2], delta[1]):
            answer = (answer[0] + target[0][0] - beacons[0][0], answer[1] + target[0][1] - beacons[0][1], )
            return answer
    # mirror
    for b in range(len(beacons)):
        beacons[b] = (size - beacons[b][0], beacons[b][1])
    answer = (size- answer[0], answer[1])
    for i in range (4):
        answer = (size- answer[1], answer[0])
        for b in range(len(beacons)):
            beacons[b] = (size - beacons[b][1], beacons[b][0])
        if calc_dist(beacons[0], beacons[1], delta[0]) and  calc_dist(beacons[0], beacons[2], delta[1]):
            answer = (answer[0] + target[0][0] - beacons[0][0], answer[1] + target[0][1] - beacons[0][1], )
            return answer

def solve_part(filename, part = 2, is_test = False):
    with open(filename, 'r') as file:
        lights = defaultdict(set)
        for line in file.read().splitlines():
            light, connection = line.split('-')
            for c in connection.split(','):
                lights[int(light)].add(int(c))
                lights[int(c)].add(int(light))
        l2 = [item for item in lights.items() if len(item[1]) == 2]
        edge = [item for item in lights.items() if len(item[1]) < 4]

        # print(l4)
        map_size = len(edge)//4+1
        light_map = {(0,0):l2[0][0]}
        # print_map(light_map, map_size)
        current_dir = 0
        current_position = [0,0]
        #Собираем границу
        while(current_position != [0, 0] or current_dir != 3):
            last_id = light_map[tuple(current_position)]
            dx, dy = dirs[current_dir]
            current_position[0] += dx
            current_position[1] += dy

            for item in lights[last_id]:
                if len(lights[item]) < 4 and item not in light_map.values():
                    light_map[tuple(current_position)] = item
                    if len(lights[item]) == 2:
                        current_dir += 1
                    break
        
        # print_map(light_map, map_size)
        for x in range(1, map_size-1):
            for y in range(1, map_size-1):
                left = light_map[x-1, y]
                top = light_map[x, y-1]
                for item in lights.items():
                    if left in item[1] and top in item[1] and len(item[1]) == 4 and item[0] not in light_map.values():
                        light_map[(x, y)] = item[0]
                        break 
        
        if part == 1:
            return(light_map[(map_size//2, map_size//2)])   
            
        # print_map(light_map, map_size)
        answer = [0,0]
        beacons = [[0,0],[0,0],[0,0]]
            
        target = [[47,30], [29,59], [56,35]]
        if is_test:
            target = [[11,20],[10,22],[12,20]]
        
        for item in light_map.items():
            if item[1] in [1,2,3]:
                beacons[item[1]-1] = item[0]
            if item[1] == 2026:
                answer = item[0]
            if is_test and item[1] == 7:
                answer = item[0]

        return find_orientation(beacons, target, answer, map_size)


def main():
    part1_answer = 6
    part2_answer = (12, 22)
    

    part1_test = solve_part('test.txt',  1)
    if (part1_test == part1_answer):
        print (f"part 1 test solved")
    else: 
        print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
        return
    print (f"part 1 answer {solve_part('data.txt', 1)}")
    
    part2_test = solve_part('test.txt', 2, True)
    if (part2_test == part2_answer):
        print (f"part 2 test solved")
    else: 
        print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
        return

    print (f"part 2 answer {solve_part('data.txt', 2)}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()