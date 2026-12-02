# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('\n','')
    print(line)    
f.close()

ind=0
garbage=False
group_depth=0
score=0
canceled=0
while ind<len(line):
    s=line[ind]
    ind+=1
    if s=='!':
        ind+=1
        continue
    if s=='<' and garbage==False:
        garbage=True
        continue
    
    if s=='>' and garbage==True:
        garbage=False
        continue
    
    if garbage==True:
        canceled+=1
        continue
    
    if s=='{':
        group_depth+=1
    if s=='}':
        score+=group_depth
        group_depth-=1
    
    
        
    


print("Part 1",score)
print("Part 2",canceled)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))