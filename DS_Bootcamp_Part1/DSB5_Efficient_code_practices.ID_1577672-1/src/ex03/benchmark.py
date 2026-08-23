#!/usr/bin/env python3

import sys
import timeit
from functools import reduce

def loop_method(oper):

    total = 0
    for i in range(1, oper + 1):
        total = total + i * i
    
    return total

def reduce_method(oper):

    total = reduce(lambda x, y: x + y * y, range(1, oper + 1), 0)

    return total

def main():

    func = sys.argv[1]
    num = int(sys.argv[2])
    oper= int(sys.argv[3])

    methods = {
        'loop': loop_method,
        'reduce': reduce_method
    }

    print(timeit.timeit(lambda: methods[func](oper), number=num))

    # print(loop_method(oper))
    # print('-------------')
    # print(reduce_method(oper))

if __name__ == '__main__':
    try:
        main()
    except IndexError:
        pass
