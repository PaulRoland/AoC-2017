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
    layers[nums[0]]=[0,1,nums[1]]
f.close()


max_layer=nums[0]
cur_layer=0
total=0
while cur_layer<=max_layer:
    
    if cur_layer in layers:
        if layers[cur_layer][0]==0:
            total+=cur_layer*layers[cur_layer][2]
        

    #update scanner:
    for layer in layers:
        ind,dr,length=layers[layer]
        ind+=dr
        if ind==0 or ind==length-1:
            dr*=-1
        layers[layer]=[ind,dr,length]
    

    cur_layer+=1
        
        


print("Part 1",total)
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))