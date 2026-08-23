#!/usr/bin/env python3

import os

# этот вариант создаёт ошибку из-за отсутсвия метода get()
# print(os.environ["VIRTUAL_ENV"])

def main():
    # этот вариант не возвращает ошибку после деактивации
    venv_path = os.environ.get("VIRTUAL_ENV")
    print(f"Your current virtual env is {venv_path}")

if __name__ == '__main__':
    main()