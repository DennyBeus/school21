#!/usr/bin/env python3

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

    result = list(filter(None, map(lambda elem: elem if elem.split('@')[1] == 'gmail.com' else None, emails)))

    return result

def main():

    short_emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    emails = short_emails * 5

    classical_result = timeit.timeit(lambda: classical_method(emails), number=1000000)
    comprehensions_result = timeit.timeit(lambda: comprehensions_method(emails), number=1000000)
    map_result = timeit.timeit(lambda: map_method(emails), number=1000000)

    answer_list = ['It is better to use a loop', 'It is better to use a list comprehension', 'It is better to use a map']
    time_list = [classical_result, comprehensions_result, map_result]

    result_dict = dict(zip(answer_list, time_list)) 

    sorted_dict = dict(sorted(result_dict.items(), key=lambda x: int(x[1])))
    val = list(sorted_dict.values())

    print(f"{list(sorted_dict)[0]}\n{val[0]} vs {val[1]} vs {val[2]}")

    print(classical_method(emails))
    print(comprehensions_method(emails))
    print(map_method(emails))
    
if __name__ == '__main__':
    main()
