def reading():
    with open('ds.csv', 'r', encoding='utf-8') as file:
        for line in file:
            writing(line)

def writing(line):
    with open('ds.tsv', 'a', encoding='utf-8') as file:
        result = []
        status = False
        for ch in line:
            if ch == '"':
                status = not status
                result.append(ch)
            elif ch == ',' and status == False:
                result.append('\t')
            else:
                result.append(ch)
                
        file.write(''.join(result))

if __name__ == '__main__':
    reading()