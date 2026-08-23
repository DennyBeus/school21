#!/usr/bin/env python3

import sys
import resource

def reading(path):
    
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            yield line

if __name__ == '__main__':
    try:
        path = sys.argv[1]
        gen = reading(path)
        
        for line in gen:
            pass

        usage = resource.getrusage(resource.RUSAGE_SELF)
        max_gb = usage.ru_maxrss / 1024 ** 3
        total_time = usage.ru_utime + usage.ru_stime
        print(f"Peak Memory Usage = {max_gb:.3f} GB")
        print(f"User Mode Time + System Mode Time = {total_time:.2f}s")
    except Exception:
        pass