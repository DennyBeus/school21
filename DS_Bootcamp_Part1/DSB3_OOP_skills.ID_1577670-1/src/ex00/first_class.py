class Must_Read:
    with open('../../data-samples/data.csv', 'r', encoding='utf-8') as file:
        for line in file:
            print(line, end='')

if __name__ == '__main__':
    Must_Read()