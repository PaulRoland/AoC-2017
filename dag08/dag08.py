# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()


def proces_instr(instr):
    ref=int(instr[6])
    value=int(reg[instr[4]])
    go=False
    if instr[5]=='==' and value==ref: go=True
    elif instr[5]=='>=' and value>=ref: go=True
    elif instr[5]=='<' and value<ref: go=True
    elif instr[5]=='<=' and value<=ref: go=True    
    elif instr[5]=='>' and value>ref: go=True
    elif instr[5]=='!=' and value!=ref: go=True         

    if go==True:
        if instr[1]=='dec':
            reg[instr[0]]-=int(instr[2])
        else:
            reg[instr[0]]+=int(instr[2])
            

f = open("input.txt", "r")
instructions=list()
reg=dict()
for i,line in enumerate(f):
    line=line.replace('\n','')
    instr=line.split(' ')
    instructions.append(instr)
    reg[instr[0]]=0
    reg[instr[4]]=0
f.close()


highest=0
for instr in instructions:
    proces_instr(instr)
    highest=max(highest,max(reg.values()))
    

print("Part 1",max(reg.values()))
print("Part 2",highest)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))