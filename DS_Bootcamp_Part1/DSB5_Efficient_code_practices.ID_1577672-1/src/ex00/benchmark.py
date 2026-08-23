#!/usr/bin/env python3

import timeit

def classical_method(emails):

    result = []
    for i in range(len(emails)):
        if emails[i].split('@')[1] == 'gmail.com':
            result.append(emails[i])
    
    return result

def list_comprehensions(emails):
    
    result = [elem for elem in emails if elem.split('@')[1] == 'gmail.com']

    return result

def main():

    short_emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    emails = short_emails * 5

    classical_result = timeit.timeit(lambda: classical_method(emails), number=1000000)
    comprehensions_result = timeit.timeit(lambda: list_comprehensions(emails), number=1000000)

    if comprehensions_result <= classical_result:
        print(f"It is better to use a list comprehension\n{comprehensions_result} vs {classical_result}")
    else:
        print(f"It is better to use a loop\n{classical_result} vs {comprehensions_result}")

    # print(classical_method(emails))
    # print('-----------------------------')
    # print(list_comprehensions(emails))

if __name__ == '__main__':
    main()
    