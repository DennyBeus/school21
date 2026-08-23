import sys

def reading():
    path = sys.argv[1]
    with open('employees.tsv', 'a', encoding='utf-8') as file:
        file.write('Name\tSurmane\tE-mail\n')
    with open(f'{path}', 'r', encoding='utf-8') as file:
        for line in file:
            writing(line)

def writing(line):
    with open('employees.tsv', 'a', encoding='utf-8') as file:
        name = line.split('@')[0].split('.')[0]
        sername = line.split('@')[0].split('.')[1]

        result = name.capitalize() + '\t' + sername.capitalize() + '\t' + line
                
        file.write(result)

if __name__ == '__main__':
    reading()