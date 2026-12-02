
def solve_part_1(filename):
    with open(filename, 'r') as file:
        points = ['r', 'o', 'y', 'g', 'b', 'v']
        for line in file.readlines():
            dist = 0
            line = line.strip()
            print(line)
            last = 'r'
            for item in line:
                if (item == last):
                    dist += len(points)
                else:
                    dist += (points.index(item) - points.index(last) + len(points)) % len(points)
                last = item
                
                # print(f'{item} {dist}')
            print(f'result {dist}')
            # print()

    pass


def solve_part_2(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
        # points = ['o', 'y', 'g', 'b', 'v', 'r']
        points = ['r', 'v', 'b', 'g', 'y', 'o']
        for line in lines:
            line = line.strip()
            print(line)
            dist = 0
            last_letter = 'r'
            for point in points:
                if point in line:
                    dist += line.count(point)*len(points)
                    last_letter = point
                # print(f'{point} {dist}')

            # print(last_letter)
            print(dist-points.index(last_letter))


def main():
    # part1_answer = 186276
    # part2_answer = 193050
    

    part1_test = solve_part_1('test.txt')
    # if (part1_test == part1_answer):
    #     print (f"part 1 test solved")
    # else: 
    #     print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
    #     return
    print (f"part 1 answer {solve_part_1('data.txt')}")
    
    part2_test = solve_part_2('test2.txt')
    # if (part2_test == part2_answer):
    #     print (f"part 2 test solved")
    # else: 
    #     print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
    #     return

    print (f"part 2 answer {solve_part_2('data.txt')}")

import os
if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()