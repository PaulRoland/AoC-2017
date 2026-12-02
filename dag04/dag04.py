# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def sort_words(words):
    sorted_words=list()
    for word in words:
        sorted_words.append(''.join(sorted(list(word))))
    return sorted_words

f = open("input.txt", "r")
p1=0
p2=0
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    words=line.split(' ')
    if len(words)==len(set(words)):
        p1+=1
    
    sorted_words=sort_words(words)
    print(words)
    print(sorted_words)
    if len(words)==len(set(sorted_words)):
        p2+=1
    
f.close()



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))