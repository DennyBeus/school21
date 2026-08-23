#!/usr/bin/env python3

import sys
import pytest
import requests
from bs4 import BeautifulSoup

def parsing(ticker, tag):

    url = f"https://finance.yahoo.com/quote/{ticker}/financials/"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Sec-CH-UA': '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
        'Sec-CH-UA-Mobile': '?0',
        'Sec-CH-UA-Platform': '"Windows"',
        'Cache-Control': 'max-age=0',
        'DNT': '1',
        'Referer': 'https://finance.yahoo.com/',
    }

    r = requests.get(url, headers=headers, timeout=10)
    if r.status_code != 200:
        raise Exception(f"статус запроса: {r.status_code}")
    if 'lookup' in r.url:
        raise ValueError(f"неверный тиккер: {ticker}")

    soup = BeautifulSoup(r.content, 'html.parser')
    block = soup.find(class_='rowTitle yf-19kim9t', string=tag)

    if block is None:
        raise ValueError(f"неверный тег: {tag}")

    numbers = block.parent.parent(class_='column')[1:]
    result = tuple([tag] + [elem.get_text().strip() for elem in numbers])

    return result

def main():

    ticker = sys.argv[1]
    tag = sys.argv[2]

    print(parsing(ticker, tag))

# pytest financial_test.py -v

def test_tuple():
    result = parsing('MSFT', 'Total Revenue')
    assert isinstance(result, tuple)

def test_ticker():
    with pytest.raises(ValueError):
        parsing('WRONG_TICKER', 'Total Revenue')

def test_tag():
    result = parsing('MSFT', 'Total Revenue')
    assert 'Total Revenue' == result[0]

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(e)
