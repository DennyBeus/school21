#!/usr/bin/env python3

import sys
import timeit

def classical_method(emails):

    result = []
    for i in range(len(emails)):
        if emails[i].split('@')[1] == 'gmail.com':
            result.append(emails[i])
    
    return result

def comprehensions_method(emails):
    
    result = [elem for elem in emails if elem.split('@')[1] == 'gmail.com']
    
    return result

def map_method(emails):

    result = filter(None, map(lambda elem: elem if elem.split('@')[1] == 'gmail.com' else None, emails))

    return result

def filter_method(emails):

    result = list(filter(lambda elem: elem.split('@')[1] == 'gmail.com', emails))

    return result

def main():

    func = sys.argv[1]
    num = int(sys.argv[2])

    short_emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    emails = short_emails * 5

    methods = {
        'loop': classical_method,
        'list_comprehension': comprehensions_method,
        'map': map_method,
        'filter': filter_method
    }

    print(timeit.timeit(lambda: methods[func](emails), number=num))

if __name__ == '__main__':
    try:
        main()
    except Exception:
        pass
