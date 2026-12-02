# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def expand_pipe(start_pipe,group_number):
    if pipes[start_pipe][0]!='no group':
        return
    
    pipes[start_pipe][0]=group_number
    
    
    for pipe in pipes[start_pipe][1]:
        if pipes[pipe][0]=='no group':
            expand_pipe(pipe,group_number)
            
        
f = open("input.txt", "r")
pipes=dict()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace(' <-> ',',').replace('\n','')
    nums=[int(d) for d in line.split(',')]
    pipes[nums[0]]=['no group',nums[1:]]
f.close()

group_number = 0
for pipe in pipes:
    if pipes[pipe][0]=='no group':
        expand_pipe(pipe,group_number)
        group_number+=1
        
counter=0
for pipe in pipes:
    if pipes[pipe][0]==0:
        counter+=1
print("Part 1",counter)
print("Part 2",group_number)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))