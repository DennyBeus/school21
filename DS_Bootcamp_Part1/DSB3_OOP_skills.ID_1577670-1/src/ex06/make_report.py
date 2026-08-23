import logging
import config
from analytics import Research, Calculations, Analytics

if __name__ == '__main__':
    logging.basicConfig(
        filename='analytics.log',
        level=logging.DEBUG,
        format='%(asctime)s %(message)s'
    )
    try:
        data = Research(config.DATA_PATH).file_reader(config.HAS_HEADER)
        print(data)
        orel, reshka = Calculations(data).counts()
        print(f'{orel} {reshka}')
        orel_percent, reshka_percent = Calculations(data).fractions(orel, reshka)
        print(f'{orel_percent} {reshka_percent}')
        predict_result = Analytics(data).predict_random(config.NUM_OF_STEPS)
        print(predict_result)
        print(Analytics(data).predict_last())
        orel_predict, reshka_predict = Analytics(data).predict_each_count(predict_result)
        Analytics(data).save_file(config.REPORT_SCHEME, orel, reshka, orel_percent, reshka_percent, config.FILE_NAME, config.FILE_FORMAT, config.NUM_OF_STEPS, orel_predict, reshka_predict)
        Research(config.DATA_PATH).send_telegram(True, config.BOT_TOKEN, config.CHAT_ID, config.LOGIN, config.PASSWORD, config.ADDRESS, config.PORT)
    except Exception:
        Research(config.DATA_PATH).send_telegram(False, config.BOT_TOKEN, config.CHAT_ID, config.LOGIN, config.PASSWORD, config.ADDRESS, config.PORT)