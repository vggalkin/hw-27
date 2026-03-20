#!/usr/bin/python3
# -*- coding: utf-8

import os
import sys


def multiply_numbers():
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    c = a * b
    print(c)
    return c

def read_file():
    with open('test.txt', 'r', encoding='utf-8') as file:
        file_content = file.read()
        print(file_content)

def files():
    os.mkdir("mydir")
    os.chdir("mydir")
    for count in [1, 2, 3]:
        with open('file' + str(count) + '.txt', 'w', encoding='utf-8') as file:
            pass
    items = os.listdir('.')
    print("Все элементы:")
    for item in items:
        print(item)

if __name__ == '__main__':
    multiply_numbers()
    read_file()
    files()
