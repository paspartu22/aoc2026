import os
from datetime import datetime

def apply_line(line, acc):
    temp_line = line
    if 'if' in line:
        line, condition = line.split(' if ')
        condition = condition.split(' ')
        if condition[1] == '>':
            if acc <= int(condition[2]):
                return acc
        else:
            if acc >= int(condition[2]):
                return acc
    line = line.split(' ')
    if line[2] == 'acc':
        return acc + int(line[4])
    else:
        return int(line[2]) - acc

def solve_eq_range(line, acc_range):

    line = line.split(' ')
    # acc = acc + -359
    if line[2] == 'acc':
        return [acc_range[0] - int(line[4]), acc_range[1] - int(line[4])]
    else:
    # acc = 2932 - acc
        return [int(line[2]) - acc_range[1], int(line[2]) - acc_range[0]]
    
def solve_part_1(filename):
    with open(filename, 'r') as file:
        acc = 2026
        for line in file.read().split('\n'):
            acc = apply_line(line, acc)
            # print(acc)
        return acc

def reverse_range(line, acc_range):
    input = solve_eq_range(line, acc_range)
    if 'if' not in line:
        return [input]
    
    condition = line.split(' if ')[1].split(' ')
    output = []
    c = int(condition[2])
    if condition[1] == '>': 
        if (acc_range[0] <= c):
            r2 = min(c, acc_range[1])
            if r2 >= acc_range[0]:
                output.append([acc_range[0], r2])
        if (input[1] > c):
            r1 = max(c+1, input[0])
            if input[1] >= r1:
                output.append([r1, input[1]])
    else:
        if (acc_range[1] >= c):
            r1 = max(c, acc_range[0])
            if r1 <= acc_range[1]:
                output.append([r1, acc_range[1]])
        if (input[0] < c):
            r2 = min(c-1, input[1])
            if input[0] <= r2:
                output.append([input[0], r2])
    return output
        
def check_bound(a1, a2):
    size1 = a1[1] - a1[0] + 1
    size2 = a2[1] - a2[0] + 1
    size_all = max(a1[1], a2[1]) - min(a1[0], a2[0]) + 1 
    if size_all <= size1+size2:
        return [min(a1[0], a2[0]),max(a1[1], a2[1])]
    else:
        return None

def merge_accs(accs):
    accs.sort()
    output = []
    slow = 0
    fast = 1
    temp_range = []
    while (fast < len(accs)):
        r_slow = accs[slow]
        if temp_range:
            r_slow = temp_range
        r_fast = accs[fast]
        cb = check_bound(r_slow, r_fast)
        if cb:
            temp_range = cb
            fast += 1
        else:
            if temp_range:
                output.append(temp_range)
                temp_range = []
            else:
                output.append(r_slow)
            slow = fast
            fast += 1

    if temp_range:
        output.append(temp_range)
        temp_range = [] 
        slow = fast
    for item in accs[slow:]:
        output.append(item)
    return output

def solve_part_2(filename):
    with open(filename, 'r') as file:
        accs = [[2026,2026]]
        for line in file.read().split('\n')[::-1]:
        
            new_accs = []
            for acc in accs:
                result = reverse_range(line, acc)
                for r in result:
                    new_accs.append(r)
 
            if len(new_accs) != len(accs):
                accs = merge_accs(new_accs) 
            else:
                accs = new_accs     
                 
        return(sum([item[1]-item[0]+1 for item in accs]))


def test(func, file, answer):
    if answer == func(file):
        print(f'{file} OK')
    else:
        print(f'{file} ERROR')

def main():
    now = datetime.now()
    test(solve_part_1, 'test.txt', 3545)
    print (f"part 1 answer {solve_part_1('data.txt')}")
    
    test(solve_part_2, 'test.txt', 40)
    print (f"part 2 answer {solve_part_2('data.txt')}")
    print (datetime.now() - now)
if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()



