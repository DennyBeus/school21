#!/usr/bin/env python3

import os
import subprocess

def main():

    subprocess.call(['pip', 'install', '-q', '-r', 'requirements.txt'], stderr=subprocess.DEVNULL)

    raw_data = subprocess.run(['pip', 'freeze'], capture_output=True, text=True)
    stdout_data = raw_data.stdout

    with open('requirements.txt', 'w', encoding='utf-8') as file:
        file.write(stdout_data)
    
    return subprocess.call(['cat', 'requirements.txt'])

if __name__ == '__main__':
    try:
        if "/ex02/lamonifi" in os.environ.get("VIRTUAL_ENV"):
            main()
        else:
            raise EnvironmentError("incorrect venv path")
    except Exception as e:
        print(e)