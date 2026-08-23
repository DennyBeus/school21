import sys
from random import randint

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

# наследуем
class Calculations(Research):
    def __init__(self, result):
        self.result = result

    def counts(self):
        orel = 0
        reshka = 0
        for line in self.result:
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
        
class Analytics(Calculations):
    def predict_random(self, count):
        predict_result = []
        for _ in range(count):
            if randint(0, 1) == 0:
                predict_result.append([0, 1])
            else:
                predict_result.append([1, 0])
        return predict_result

    def predict_last(self):
        return self.result[-1]

if __name__ == '__main__':
    try:
        data = Research(sys.argv[1]).file_reader(has_header=True)
        print(data)
        orel, reshka = Calculations(data).counts()
        print(f'{orel} {reshka}')
        print(*Calculations(data).fractions(orel, reshka))
        print(Analytics(data).predict_random(3))
        print(Analytics(data).predict_last())
    except Exception as e:
        print(e)
