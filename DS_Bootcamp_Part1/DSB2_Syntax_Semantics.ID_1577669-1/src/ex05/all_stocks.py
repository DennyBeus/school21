import sys

def search():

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
        input_list = sys.argv[1].split(', ')
        for i in range(len(input_list)):
            input_list[i] = input_list[i].strip()
        for i in input_list:
            if i == '' or ' ' in i or ',' in i:
                return
        for i in input_list:
            if i.upper() in REVERSE_COMPANIES.keys():
                print(f"{i.upper()} is a ticker symbol for {REVERSE_COMPANIES[i.upper()]}")
            elif i.capitalize() in COMPANIES.keys():
                print(f"{i.capitalize()} stock price is {STOCKS[COMPANIES[i.capitalize()]]}")
            else:
                print(f"{i} is an unknown company or an unknown ticker symbol")    
    elif len(sys.argv) > 2:
        return

if __name__ == '__main__':
    search()