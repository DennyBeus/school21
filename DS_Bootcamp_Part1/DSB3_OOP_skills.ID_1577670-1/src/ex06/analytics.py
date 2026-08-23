import logging
import requests
from random import randint

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self, has_header=True):
        logging.debug('считываем из файла данные')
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
    
    def send_telegram(self, status, bot_token, chat_id, login, password, address, port):
        if status:
            message = 'The report has been successfully created'
        else:
            message = "The report hasn't been created due to an error."
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        proxies={'https': f'http://{login}:{password}@{address}:{port}'}
        requests.post(url, json={"chat_id": chat_id, "text": message}, proxies=proxies)


class Calculations(Research):
    def __init__(self, result):
        self.result = result

    def counts(self):
        logging.debug('считаем кол-во орлов и решек')
        orel = 0
        reshka = 0
        for line in self.result:
            if line[0] == 1:
                orel += 1
            else:
                reshka += 1
        return orel, reshka

    def fractions(self, orel, reshka):
        logging.debug('считаем процент орлов и решек')
        total = orel + reshka
        orel_percent = int(orel / total * 10000) / 10000
        reshka_percent = int(reshka / total * 10000) / 10000
        return orel_percent, reshka_percent
        
class Analytics(Calculations):
    def predict_random(self, count):
        logging.debug('генерируем предсказание')
        predict_result = []
        for _ in range(count):
            if randint(0, 1) == 0:
                predict_result.append([0, 1])
            else:
                predict_result.append([1, 0])
        return predict_result

    def predict_last(self):
        logging.debug('выводим последний элемент из file_reader')
        return self.result[-1]
    
    def predict_each_count(self, predict_result):
        logging.debug('считаем кол-во орлов и решек из предсказания')
        orel_predict = 0
        reshka_predict = 0
        for line in predict_result:
            if line[0] == 1:
                orel_predict += 1
            else:
                reshka_predict += 1
        return orel_predict, reshka_predict
    
    def save_file(self, scheme, orel, reshka, orel_percent, reshka_percent, file_name, file_format, num_of_steps, orel_predict, reshka_predict):
        logging.debug('генерируем репорт')
        with open(f'{file_name}.{file_format}', 'w', encoding='utf-8') as file:
            total = orel + reshka
            report = scheme.format(total=total, orel=orel, reshka=reshka, 
                                   orel_percent=orel_percent * 100, reshka_percent=reshka_percent * 100, 
                                   num_of_steps=num_of_steps, orel_predict=orel_predict, 
                                   reshka_predict=reshka_predict)
            file.write(report)
