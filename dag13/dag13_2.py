# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
layers=dict()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    nums=[int(d) for d in line.split(': ')]
    layers[nums[0]]=nums[1]
f.close()

max_layer=nums[0]
cur_layer=0
delay=0
severity=list()

while True:
    cur_layer=0
    total=0
    caught=False
    while cur_layer<=max_layer:
        tim = cur_layer + delay
        if cur_layer in layers:
            if tim% (2*(layers[cur_layer]-1))==0:
                total+=cur_layer*layers[cur_layer]
                caught=True
                if delay!=0:
                    break
        cur_layer+=1
    
    severity.append(total)
    if caught==False:
        break
    delay+=1
        
print("Part 1",severity[0])
print("Part 2",delay)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))