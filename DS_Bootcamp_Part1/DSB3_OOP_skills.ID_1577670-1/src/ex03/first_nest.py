import sys

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self, has_header=True):
        with open(f'{self.path}', 'r', encoding='utf-8') as file:
            lines = [line.strip() for line in file]

            result = []
            for index, line in enumerate(lines):
                if index == 0 and has_header:
                    continue
                else:
                    result.append(list(map(int, line.split(','))))
        
        if len(lines) < 2:
            raise ValueError('low data in file')

        for i, line in enumerate(lines):
            parts = line.split(',')
            if len(parts) != 2:
                raise ValueError('not 2 parts in line')
            if i == 0 and has_header:
                continue
            if parts != ['0', '1'] and parts != ['1', '0']:
                raise ValueError('wrong combination')
                
        return result
    
    # вложенность
    class Calculations:
        def counts(self, result):
            orel = 0
            reshka = 0
            for line in result:
                if line[0] == 1:
                    orel += 1
                else:
                    reshka += 1
            return orel, reshka
        
        def fractions(self, orel, reshka):
            total = orel + reshka
            orel_percent = int(orel / total * 10000) / 10000
            reshka_percent = int(reshka / total * 10000) / 10000
            return orel_percent, reshka_percent
            
if __name__ == '__main__':
    try:
        data = Research(sys.argv[1]).file_reader(has_header=True)
        print(data)
        orel, reshka = Research.Calculations().counts(data)
        print(f'{orel} {reshka}')
        print(*Research.Calculations().fractions(orel, reshka))
    except Exception as e:
        print(e)