# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()


def forward(pos,n):
    for i in range(n):
        pos=spinlock[pos]
    return pos

inp=349

spinlock={0:0}
cur=1
pos=0
for n in range(1,2018):
    #Find the new position to insert
    pos=forward(pos,inp)
    
    #Insert into linked list
    spinlock[n]=spinlock[pos]
    spinlock[pos]=n
    
    
    pos=n

print("Part 1",spinlock[2017])

spinlock={0:0}
pos=0
nulpos=0
for n in range(1,50000001):
    #Find the new position to insert
    pos=forward(pos,inp)
    
    #Insert into linked list
    spinlock[n]=spinlock[pos]
    spinlock[pos]=n
    pos=n


print("Part 2",spinlock[0])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))