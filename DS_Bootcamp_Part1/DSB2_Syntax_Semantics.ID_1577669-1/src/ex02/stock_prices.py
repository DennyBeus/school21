import sys

def name_to_price():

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

    if len(sys.argv) == 2:
        name = sys.argv[1]
        try:
            print(STOCKS[COMPANIES[name]])
        except KeyError:
            try:
                print(STOCKS[COMPANIES[name[0].upper() + name[1:].lower()]])
            except (KeyError, IndexError):
                print('Unknown company')     
    elif len(sys.argv) > 2:
        return

if __name__ == '__main__':
    name_to_price()