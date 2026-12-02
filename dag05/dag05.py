# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()
instr=list()
f = open("input.txt", "r")

for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    instr.append(int(line))
f.close()

steps=0
ind=0
while ind<len(instr):
    steps+=1
    old_ind=ind
    ind+=instr[ind]
    instr[old_ind]+=1
print("Part 1",steps)


instr=list()
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    instr.append(int(line))

f.close()

steps=0
ind=0
while ind<len(instr):
    steps+=1
    old_ind=ind
    ind+=instr[ind]
    if instr[old_ind]>=3:
        instr[old_ind]-=1
    else:
        instr[old_ind]+=1
        
print("Part 2",steps)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))