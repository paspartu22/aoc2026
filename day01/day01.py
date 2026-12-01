from collections import defaultdict
with open('day01/data.txt', 'r') as file:
    lines = defaultdict(int)
    for line in file:
        lines[int(line)] += 1;
    lines = [k for k, v in sorted(lines.items(), key=lambda item: item[1])]
    part1 = lines[-1] * lines[-2] * lines[-3]
    part2 = lines[0] * lines[1] * lines[2]
    print(f'part1 {part1}')
    print(f'part2 {part2}')
    

    