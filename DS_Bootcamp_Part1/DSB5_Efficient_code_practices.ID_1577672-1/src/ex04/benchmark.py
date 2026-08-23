#!/usr/bin/env python3

import timeit
import random
from collections import Counter

def create_dict(lst):

    result = dict(Counter(lst))

    return result

def top_ten(lst):

    result = dict(Counter(lst).most_common(10))

    return result

def slow_dict(lst):
    result = {}
    for i in range(len(lst)):
        if result.get(lst[i]) == None:
            result[lst[i]] = 1
        else:
            result[lst[i]] += 1

    return result

def slow_top(lst):

    counts = slow_dict(lst)
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    result = dict(sorted_counts[:10])

    return result

def main():

    lst = [random.randint(0, 100) for x in range(1000000)]

    print(f"my function: {timeit.timeit(lambda: slow_dict(lst), number=1)}")
    print(f"Counter: {timeit.timeit(lambda: create_dict(lst), number=1)}")
    print(f"my top: {timeit.timeit(lambda: slow_top(lst), number=1)}")
    print(f"Counter's top: {timeit.timeit(lambda: top_ten(lst), number=1)}")

    # print('-----------')
    # print(top_ten(lst))
    # print(slow_top(lst))

if __name__ == '__main__':
    main()
