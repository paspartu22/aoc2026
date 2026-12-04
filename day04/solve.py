import os

def check_template(task, template):
    chunks = [template]
    while task:
        c = task[:len(template)]
        task = task[len(template):]
        chunks.append(c)
    chunks[-1] += '?'*(len(chunks[0])-len(chunks[-1]))
    for i in range(len(chunks[0])):
        letter = '?'
        for j in range(len(chunks)):
            if chunks[j][i] != '?' and letter != chunks[j][i]:
                if letter == '?':
                    letter = chunks[j][i]
                else:
                    return 0
    return 1

def solve_part_1(filename):
    with open(filename, 'r') as file:
        result = []
        for task in file.read().splitlines():
            template = ""
            i = 0
            while 1:
                template += task[i]
                i+=1
                if (check_template(task, template)):
                   result.append(template)
                   break
        return sum([len(r) for r in result]) 

def solve_part_2(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    pass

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
    
    part2_test = solve_part_1('test copy.txt')
    if (part2_test == part2_answer):
        print (f"part 2 test solved")
    else: 
        print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
        # return

    print (f"part 2 answer {solve_part_1('data copy.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()