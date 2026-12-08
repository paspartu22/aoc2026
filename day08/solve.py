import os


def solve_part_1(filename):
    with open(filename, 'r') as file:
        lines = file.read().splitlines()
        password = lines[0].split(' ')[-1]
        start = int(lines[1].split(' ')[-1])
        lenght = int(lines[2].split(' ')[-1])
        move = 0
        seed_len = len(password)
        # print (len(password))
        password += password[0]
        # print (len(password))
        while(1):
            move += 1
            # print (len(password))
            # print(seed_len + (move//2*(move+1)) + (move%2*(move//2+1)))
            password += password[2*move:move-1:-1]
            if len(password) > start+lenght:
                return password[start-1:start+lenght-1]

import math
def position_to_move(seed_len, position): 
    if (position <= seed_len):
        return 0
    return math.ceil((-1 + (1+4*(position - seed_len)*2)**0.5) / 2)

def len_of_move(seed_len, move):
    return seed_len + ((move**2 + move) /2) 

def reverse_move(seed_len, move_num, char_point):
    if (char_point < seed_len):
        return char_point
    char_num = char_point - seed_len
    num_id = 2*move_num - char_num - 2
    return num_id

def get_prev_id(seed_len, id):
    move_id = position_to_move(seed_len, id+1)
    move_len = len_of_move(seed_len, move_id-1)
    char_id = int(reverse_move(move_len, move_id, id))
    return char_id

def solve_part_2(filename):
    with open(filename, 'r') as file:
        lines = file.read().splitlines()
        seed = lines[0].split(' ')[-1]
        start = int(lines[1].split(' ')[-1])
        lenght = int(lines[2].split(' ')[-1])
        long_start = 100000000000000
        with open ('output.txt', 'w') as output:
            answer = ""
            for i in range(start - 1 + long_start, start + lenght - 1 + long_start):
                
                id = i
                positions = [id]
                while id >= len(seed):
                    id = get_prev_id(len(seed), id)
                    positions.append(id)
                answer += seed[id]
                output.write(f'{str(positions)[1:-1]}\n')

                # print (f'{i}  {password[id]}')
            # print (answer)
        return answer


def main():
    part1_answer = "dceacbed"
    part2_answer = "edebcaac"
    

    part1_test = solve_part_1('test.txt')
    if (part1_test == part1_answer):
        print (f"part 1 test solved")
    else: 
        print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
        return
    print (f"part 1 answer {solve_part_1('data.txt')}")
    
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