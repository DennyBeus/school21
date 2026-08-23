import config
from analytics import Research, Calculations, Analytics

if __name__ == '__main__':
    try:
        data = Research(config.DATA_PATH).file_reader(config.HAS_HEADER)
        print(data)
        orel, reshka = Calculations(data).counts()
        print(*Calculations(data).counts())
        orel_percent, reshka_percent = Calculations(data).fractions(orel, reshka)
        print(*Calculations(data).fractions(orel, reshka))
        predict_result = Analytics(data).predict_random(config.NUM_OF_STEPS)
        print(Analytics(data).predict_random(config.NUM_OF_STEPS))
        print(Analytics(data).predict_last())
        orel_predict, reshka_predict = Analytics(data).predict_each_count(predict_result)
        Analytics(data).save_file(config.REPORT_SCHEME, orel, reshka, orel_percent, reshka_percent, config.FILE_NAME, config.FILE_FORMAT, config.NUM_OF_STEPS, orel_predict, reshka_predict)
    except Exception as e:
        print(e)