# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()


A,B=[699,124]
p1=0
p2=0
for i in range(0,40000000):
    A=(A*16807)%2147483647
    B=(B*48271)%2147483647
  
    if A%(2**16)==B%(2**16):
        print(i,"joe")
        p1+=1

    
A,B=[699,124]
for i in range(0,5000000):
    while True:
        A=(A*16807)%2147483647
        if A%4==0:
            break
    
    while True:
        B=(B*48271)%2147483647
        if B%8==0:
            break


    if A%(2**16)==B%(2**16):
        print(i,"joe")
        p2+=1
    



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))