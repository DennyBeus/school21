class Research:
    def file_reader(self):
        with open('../../data-samples/data.csv', 'r', encoding='utf-8') as file:
            lines = []
            for line in file:
                lines.append(line)
            result = ''.join(lines)
        return result

if __name__ == '__main__':
    print(Research().file_reader())