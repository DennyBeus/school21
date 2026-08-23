import sys

def reading():
    email = sys.argv[1]
    with open(f'employees.tsv', 'r', encoding='utf-8') as file:
        for line in file:
            if email in line:
                writing(line)

def writing(line):
    with open('answer.txt', 'a', encoding='utf-8') as file:
        name = line.split('\t')[0]
        file.write(f"{name}, добро пожаловать в нашу команду! Мы уверены, что работать вместе с тобой будет очень приятно. Для нас это важно - мы стремимся, чтобы в компании работались именно такие люди.")

if __name__ == '__main__':
    reading()