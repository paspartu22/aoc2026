import os

def check_template(task, template):
    for i, char in enumerate(task):
        if char != '?' and template[i%len(template)] == '?':
            template = template[:i%len(template)] + char + template[i%len(template)+1:]
        elif char != '?'and char != template[i%len(template)]:
            return 0
    return 1

def solve(data):
    result = 0
    for task in data.splitlines():
        for i in range(len(task)):
            if (check_template(task, task[:i+1])):
                result += (i+1)
                break
    return result 

def solve_part_1(filename):
    with open(filename, 'r') as file:
        return solve(file.read())

def solve_part_2(filename):
    with open(filename, 'r') as file:
        return solve(file.read().replace("\n", ""))

def main():
    part1_answer = 16
    part2_answer = 16
    

    part1_test = solve_part_1('test.txt')
    if (part1_test == part1_answer):
        print (f"part 1 test solved")
    else: 
        print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
        return
    print (f"part 1 answer {solve_part_1('data.txt')}")
    
    part2_test = solve_part_2('test2.txt')
    if (part2_test == part2_answer):
        print (f"part 2 test solved")
    else: 
        print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
        return

    print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()