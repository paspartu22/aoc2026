import os

class Button:
    def __init__(self, str):
        str = str[1:-1]
        self.value = ""
        self.value2 = ""
        if '*' in str:
            self.type = '*'
            self.value = int(str[1:])
        elif '/' in str:
            self.type = '/'
            self.value = int(str[1:])
        elif '->' in str:
            self.type = '->'
            self.value, self.value2 = str.split('->')
        elif str == 'oct':
            self.type = 'oct'
        elif str == 'bksp':
            self.type = 'bksp'
        else:
            self.type = '+'
            self.value = int(str)

    def __str__(self) -> str:
        return f'{self.type} {self.value} {self.value2}'

    def press(self, input):
        if self.type == '+':
            return int(str(input)+str(self.value))
        if self.type == '*':
            return input*self.value
        if self.type == '/':
            return input//self.value
        if self.type == '->':
            return int(str(input).replace(str(self.value), str(self.value2)))
        if self.type == 'oct':
            return int(str(oct(input))[2:])
        if self.type == 'bksp':
            if input > 9:
                return int(str(input)[:-1])
            else:
                return 0
        return
        

def solve_part_1(filename):
    with open(filename, 'r') as file:
        buttons = [Button(b) for b in file.read().split(' ')]
        values = {}
        for a in buttons:
            for b in buttons:
                for c in buttons:
                    values[c.press(b.press(a.press(0)))] = f'{a} | {b} | {c}'
        return sum(values)


def solve_part_2(filename):
    with open(filename, 'r') as file:
        buttons = [Button(b) for b in file.read().split(' ')]
        
        values = {0:[]}
        keys = []
        while (1):
            if len(keys) == len(values.keys()):
                break
            keys = values.copy()
            for k in keys:
                if len(values[k]) == len(buttons):
                    continue 
                for b in buttons:
                    new_value = b.press(k)
                    values[k].append(b)
                    if new_value < 10000 and new_value not in values:
                        values[new_value] = []
        
        return sum(values)

def main():
    part1_answer = 4268
    part2_answer = 35332647
    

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