import os
import pprint

def solve_part_1(filename):
    with open(filename, 'r') as file:
        tasks = file.read().split('\n\n')
        for task in tasks:
            points = []
            size = {'x': 0, 'y': 0}
            for y,line in enumerate(task.splitlines()):
                size['y'] = y+1
                size['x'] = len(line)
                for x, char in enumerate(line):
                    if (char == '#'):
                        points.append((x,y))
            print(f' {size['x']} {size['y']} {points}')
            result = 0
            for point in points:
                for point2 in points:
                    if point != point2 and abs(point[0]-point2[0]) == abs(point[1]-point2[1]) and (point[0], point2[1]) in points and (point2[0], point[1]) in points:
                        result += 1
            print(result//4)


def check_sqare(points, p1, p2, size):
    if (p1[0] > p2[0] or p1[1] > p2[1]):
        return 
    if (p1 == p2):
        return 
    dx = abs(p1[0]-p2[0])
    dy = abs(p1[1]-p2[1])
    mx = min(p1[0], p2[0]) + dx/2
    my = min(p1[1], p2[1]) + dy/2
    p3 = (mx+dy/2, my-dx/2)
    p4 = (mx-dy/2, my+dx/2)
    if (p3 in points and p4 in points):
        sqare = []
        for x in range(size['x']):
            for y in range(size['y']):
                if (x,y) == p1:
                    sqare.append(p1)
                if (x,y) == p2:
                    sqare.append(p2)
                if (x,y) == p3:
                    sqare.append(p3)
                if (x,y) == p4:
                    sqare.append(p4)
                    
        return sqare
    return

def solve_part_2(filename, istest = False):
    with open(filename, 'r') as file:
        tasks = file.read().split('\n\n')
        for task in tasks:
            task = task.splitlines()
            result_test = 0
            if istest:
                result_test = task[0]
                task = task[1:]
            points = []
            size = {'x': 0, 'y': 0}
            for y,line in enumerate(task):
                size['y'] = y+1
                size['x'] = len(line)
                for x, char in enumerate(line):
                    if (char == '#'):
                        points.append((x,y))
            # print(f' {size['x']} {size['y']} {points}')
            result = []
            for point in points:
                for point2 in points:
                    sqare = check_sqare(points, point, point2, size)
                    if sqare and sqare not in result:
                        result.append(sqare)
            pprint.pprint(result)
            print(f'{result_test} == {len(result)}')

def main():
    # part1_answer = 186276
    # part2_answer = 193050
    

    # part1_test = solve_part_1('test.txt')
    # if (part1_test == part1_answer):
    #     print (f"part 1 test solved")
    # else: 
    #     print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
    #     return
    # print (f"part 1 answer {solve_part_1('data.txt')}")
    
    part2_test = solve_part_2('test2.txt', 1)
    # if (part2_test == part2_answer):
    #     print (f"part 2 test solved")
    # else: 
    #     print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
    #     return

    print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()