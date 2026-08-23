import sys

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self):
        with open(f'{self.path}', 'r', encoding='utf-8') as file:
            lines = [line.strip() for line in file]
        
        header = lines[0].split(',')
        if len(header) != 2:
            raise ValueError('error in header')
        
        if len(lines) < 2:
            raise ValueError('low data in file')

        for line in lines:
            if line.split(',') != header:
                parts = line.split(',')
                if len(parts) != 2:
                    raise ValueError('not 2 parts in line')
                if parts != ['0', '1'] and parts != ['1', '0']:
                    raise ValueError('wrong combination')
        
        return '\n'.join(lines)

if __name__ == '__main__':
    try:
        print(Research(sys.argv[1]).file_reader())
    except Exception as e:
        print(e)