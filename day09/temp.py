with open('day09/temp.txt') as file:
    count = 1
    for item in file.read():
        if item.isdigit() and item != '2':
            
            count *= (int(item)-2)*2
    print(count)