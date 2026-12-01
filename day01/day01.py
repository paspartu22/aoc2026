import os
from collections import defaultdict

def solve_part_1(filename):
    with open(filename, 'r') as file:
        lines = defaultdict(int)
        for line in file:
            lines[int(line)] += 1;
        lines = sorted(lines.items(), key=lambda item: item[1])
        return lines[-1][0] * lines[-2][0] * lines[-3][0]
    
    
def solve_part_2(filename):
    with open(filename, 'r') as file:
        lines = defaultdict(int)
        for line in file:
            lines[int(line)] += 1;
        lines = sorted(lines.items(), key=lambda item: item[1])
        return lines[0][0] * lines[1][0] * lines[2][0]

def main():
    part1_answer = 186276
    part2_answer = 193050
    

    part1_test = solve_part_1('test.txt')
    if (part1_test == part1_answer):
        print (f"part 1 test solved")
    else: 
        print (f"part 1 test error")        
        return
    print (f"part 1 answer {solve_part_1('data.txt')}")
    
    part2_test = solve_part_2('test.txt')
    if (part2_test == part2_answer):
        print (f"part 2 test solved")
    else: 
        print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
        return

    print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()