import os


def solve_part_1(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    pass

def solve_part_2(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    pass

def main():
    part1_answer = 186276
    part2_answer = 193050
    

    part1_test = solve_part_1('test.txt')
    if (part1_test == part1_answer):
        print (f"part 1 test solved")
    else: 
        print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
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