import os
from pprint import pprint
from collections import defaultdict
def print_map(points):
    x_min = 10000000
    x_max = 0
    y_min = 10000000
    y_max = 0

    for p in points.values():
        x_min = min(x_min, p[0])
        x_max = max(x_max, p[0])
        y_min = min(y_min, p[1])
        y_max = max(y_max, p[1])
    p = [(x,y) for x,y in points.values()]
    # while(1):
    #     new_p = [[x,y] for x,y in points.values() if x > x_min and x < x_max and y > y_min and y < y_max]
    #     if len(new_p)/len(points.values()) < 0.2:
    #         break
    #     x_min += 1
    #     x_max -= 1
    #     y_min += 1
    #     y_max -= 1
    # new_p = [(x,y) for x,y in points.values() if x > x_min and x < x_max and y > y_min and y < y_max]
    print (x_max - x_min)
    print (y_max - y_min)
    
    with open('output.txt', 'w') as file:

        for y in range(y_min, y_max):
            print((y-y_min)*100 //  (y_max-y_min))
            line = ""
            for x in range(x_min, x_max):
                if (x, y) in p:
                    line += '#'
                else:
                    line += ' '
            # print(line)
            file.write(line)
            file.write('\n')

def solve_part_1(filename):
    with open(filename, 'r') as file:
        points = {}
        plus_points = defaultdict(list)
        between_points = defaultdict(list)
        for line in file.read().splitlines():
            point, data = line.split(' is ')
            data = data.split(' ')
            if 'between' in data:
                between_points[point].append([data[1], data[3]])
            elif 'from' in data:
                plus_points[point].append([data[2], int(data[0].split(',')[0]), int(data[0].split(',')[1])])
            else:
                points[point] = [int(data[1].split(',')[0]),int(data[1].split(',')[1])]
        lines = len(points) + sum([len(i) for i in plus_points.values()]) + sum([len(i) for i in between_points.values()])
        print(lines)
        # print(plus_points)
        # print(between_points)
        last_len = 0
        while(1):
            if last_len == len(points):
                break
            last_len = len(points)
            print(last_len)
            for point, targets in plus_points.items():
                new_targets = targets.copy()
                for target in targets:
                    if point not in points and target[0] in points:
                        points[point] = [points[target[0]][0] + target[1], points[target[0]][1] + target[2]]
                        new_targets.remove(target)
                    if target[0] not in points and point in points:
                        points[target[0]] = [points[point][0] - target[1], points[point][1] - target[2]]
                        new_targets.remove(target)
                if new_targets:
                    plus_points[point] = new_targets
                else:
                    plus_points[point] = []

            for point, targets in between_points.items():
                new_targets = targets.copy()
                for target in targets:
                    if point not in points and target[0] in points and target[1] in points :
                        points[point] = [(points[target[0]][0] + points[target[1]][0])//2, (points[target[0]][1] + points[target[1]][1])//2]
                        new_targets.remove(target)
                    if point in points and target[0] in points and target[1] not in points:
                        points[target[1]] = [points[point][0] - (points[target[0]][0] - points[point][0]), points[point][1] - (points[target[0]][1] - points[point][1])]
                        new_targets.remove(target)
                    if point in points and target[0] not in points and target[1] in points:
                        points[target[0]] = [points[point][0] - (points[target[1]][0] - points[point][0]), points[point][1] - (points[target[1]][1] - points[point][1])]
                        new_targets.remove(target)
                if new_targets:
                    between_points[point] = new_targets
                else:
                    between_points[point] = []
        pprint(points)
        between_points = [i for i in between_points.items() if len(i[1]) > 0]
        plus_points = [i for i in plus_points.items() if len(i[1]) > 0]
        pprint(between_points)
        pprint(plus_points)
        print (points['X'])
        # print_map(points)
        return points['SHOVEL']
    pass

from z3 import Real, Solver, sat

def solve_part_2(filename):
    with open(filename, 'r') as file:
        points = {}
        s = Solver()
        for line in file.read().splitlines():
            s.push()
            point, data = line.split(' is ')
            data = data.split(' ')
            if point not in points:
                points[point] = [Real(f'{point}_x'),Real(f'{point}_y')]
            if 'between' in data:
                if data[1] not in points:
                    points[data[1]] = [Real(f'{data[1]}_x'), Real(f'{data[1]}_y')]
                if data[3] not in points:
                    points[data[3]] = [Real(f'{data[3]}_x'), Real(f'{data[3]}_y')]
                s.add(2* points[point][0] == points[data[1]][0] + points[data[3]][0])
                s.add(2* points[point][1] == points[data[1]][1] + points[data[3]][1])
                # between_points[point].append([data[1], data[3]])
            elif 'from' in data:
                if data[2] not in points:
                    points[data[2]] = [Real(f'{data[2]}_x'), Real(f'{data[2]}_y')]
                s.add(points[point][0] == points[data[2]][0] + int(data[0].split(',')[0]))
                s.add(points[point][1]  == points[data[2]][1] + int(data[0].split(',')[1]))
                # plus_points[point].append([data[2], int(data[0].split(',')[0]), int(data[0].split(',')[1])])
            else:
                s.add(points[point][0] == int(data[1].split(',')[0]))
                s.add(points[point][1] == int(data[1].split(',')[1]))
                # points[point] = [int(data[1].split(',')[0]),int(data[1].split(',')[1])]
                
            # if s.check() != sat:
                # print (line)
                # s.pop()

        assert s.check() == sat
        m = s.model()
        
        for name, (x, y) in sorted(points.items()):
            vx = m.eval(x, model_completion=True)
            vy = m.eval(y, model_completion=True)
            if not vx.is_int_value() or not vy.is_int_value():
                print(name, vx, vy)
        # print('solved')
        # print(m[points['SHOVEL'][0]].as_long(), m[points['SHOVEL'][1]].as_long())

        # if 'X' in points:
        #     print(m[points['X'][0]].as_long(), m[points['X'][1]].as_long())
        
    pass

def main():
    part1_answer = [10185, 13797]
    part2_answer = 193050
    

    # part1_test = solve_part_1('test.txt')
    # if (part1_test == part1_answer):
    #     print (f"part 1 test solved")
    # else: 
    #     print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
    #     return
    # print (f"part 1 answer {solve_part_1('data.txt')}")
    
    part2_test = solve_part_2('test.txt')
    # if (part2_test == part2_answer):
    #     print (f"part 2 test solved")
    # else: 
    #     print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
    #     return

    print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()