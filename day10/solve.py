import os
from queue import PriorityQueue

directions = [[1,0],[0,1],[-1,0],[0,-1]]

def BFS(points, start, end):


    # Create a queue for BFS
    queue = [[start]]
    visited = [start]
    while queue:

        # Dequeue a vertex from
        # queue and print it
        s = queue.pop(0)
        for i in points[s[-1]]:
            q = s.copy()
            q.append(i)
            if i in end:
                return (len(q)-1, i)
            if i not in visited:
                queue.append(q)
                visited.append(i)

def solve_part_1(filename):
    with open(filename, 'r') as file:
        answer = 1
        for task in file.read().split('\n\n'):
            points = {}
            robots = []
            safe = []
            for y, line in enumerate(task.split('\n')):
                for x, item in enumerate(line):
                    if item == '@':
                        robots.append((x,y))
                        points[(x,y)] = []
                    elif item == 'S':
                        safe.append((x,y))
                        points[(x,y)] = []
                    elif item == '.':
                        points[(x,y)] = []
            for (p_x, p_y), con in points.items():
                for d in directions:
                    new_x = p_x + d[0]
                    new_y = p_y + d[1]
                    if (new_x, new_y) in points:
                        con.append((new_x, new_y)) 
            task_answer = []
            for robot in robots:
                len, pos = BFS(points, robot, safe)
                task_answer.append(len)
            print(task_answer)
            answer*=(sum(task_answer))
        print(answer)
        
        return answer

def score_position(robots, safe):
    value = 0
    for i,r in enumerate(robots):
        value += (abs(r[0]-safe[i][0])+abs(r[1]-safe[i][1]))
    # return 1
    return value

def find_path_p2(points, robots, safe):
    q = PriorityQueue()
    q.put((score_position(robots, safe), robots))
    # q = []
    # q.append(robots)
    visited = {tuple(robots): []}
    answer = None
    while(not q.empty()):
        score,s = q.get(0)
        # s = q.pop(0)
        # 
        commands = visited[tuple(s)]
        if answer and score//len(s)*2+len(commands) > len(answer):
            continue
        for d in directions:
            new_s = s.copy()
            for i,r in enumerate(s):
                new_x, new_y = (r[0]+d[0],r[1]+d[1])
                if (new_x, new_y) in points:
                    new_s[i] = (new_x, new_y)
            if tuple(new_s) not in visited or len(visited[tuple(new_s)]) > len(commands)+1:
                new_item = commands.copy()
                new_item.append(d)
                visited[tuple(new_s)] = new_item
                q.put((score_position(new_s, safe),new_s))
                # q.append(new_s)
                safe_check = [r for i,r in enumerate(new_s) if r == safe[i]]
                if len(safe_check) == len(new_s):
                    answer = visited[tuple(new_s)]  
                    print(len(answer))              

    return len(answer)

def solve_part_2(filename):

    with open(filename, 'r') as file:
        answer = 1
        for task in file.read().split('\n\n'):
            points = {}
            robots = []
            safe = []
            for y, line in enumerate(task.split('\n')):
                for x, item in enumerate(line):
                    if item == '@':
                        robots.append((x,y))
                        points[(x,y)] = []
                    elif item == 'S':
                        safe.append((x,y))
                        points[(x,y)] = []
                    elif item == '.':
                        points[(x,y)] = []
            for (p_x, p_y), con in points.items():
                for d in directions:
                    new_x = p_x + d[0]
                    new_y = p_y + d[1]
                    if (new_x, new_y) in points:
                        con.append((new_x, new_y)) 
            safe_ordered = []
            for robot in robots:
                len, pos = BFS(points, robot, safe)
                safe_ordered.append(pos)

            task_answer = find_path_p2(points, robots, safe_ordered)
            print(task_answer)
            answer*=task_answer
        print(answer)
        
        return answer
def main():
    part1_answer = 48384
    part2_answer = 11424
    

    # part1_test = solve_part_1('test.txt')
    # if (part1_test == part1_answer):
    #     print (f"part 1 test solved")
    # else: 
    #     print (f"part 1 test error, result shuld be {part1_answer} but you got {part1_test}")
    #     return
    # print (f"part 1 answer {solve_part_1('data.txt')}")
    
    part2_test = solve_part_2('test.txt')
    if (part2_test == part2_answer):
        print (f"part 2 test solved")
    else: 
        print (f"part 2 test error, result shuld be {part2_answer} but you got {part2_test}")
    #     return

    print (f"part 2 answer {solve_part_2('data.txt')}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()