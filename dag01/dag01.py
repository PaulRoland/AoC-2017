# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
for i,line in enumerate(f):
    data=[int(d) for d in line]
    
f.close()

p1=0
p2=0
for ind,a in enumerate(data):
    ind_1=(ind+1)%len(data)
    ind_2=(ind+len(data)//2)%len(data)
    
    if a==data[ind_1]:
        p1+=a
    if a==data[ind_2]:
        p2+=a


print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))