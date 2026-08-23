import sys

def ticker_to_name_and_price():

    COMPANIES = {
    'Apple': 'AAPL',
    'Microsoft': 'MSFT',
    'Netflix': 'NFLX',
    'Tesla': 'TSLA',
    'Nokia': 'NOK'
    }

    STOCKS = {
    'AAPL': 287.73,
    'MSFT': 173.79,
    'NFLX': 416.90,
    'TSLA': 724.88,
    'NOK': 3.37
    }

    REVERSE_COMPANIES = {v: k for k, v in COMPANIES.items()}

    if len(sys.argv) == 2:
        ticker = sys.argv[1]
        try:
            print(REVERSE_COMPANIES[ticker], STOCKS[ticker])
        except KeyError:
            try:
                print(REVERSE_COMPANIES[ticker.upper()], STOCKS[ticker.upper()])
            except KeyError:
                print('Unknown ticker')     
    elif len(sys.argv) > 2:
        return

if __name__ == '__main__':
    ticker_to_name_and_price()
