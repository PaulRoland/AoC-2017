# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
current_state='A'
line_counter=0
instr=dict()
begin_state=f.readline()[-3]
nsteps=int(f.readline()[-16:-8])
for line in f:
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    if line=='':
        continue
    print(line)
    if 'In state ' in line:
        line_counter=0
        current_state=line[-2]
        continue
    
    line_counter+=1
    if line_counter==1:
        check_value=int(line[-2])
    if line_counter==2:
        write_value=int(line[-2])        
    if line_counter==3:
        if 'right' in line:
            direction=1
        else:
            direction=-1
    if line_counter==4:
        new_state=line[-2]
        instr[(current_state,check_value)]=(write_value,direction,new_state)
        line_counter=0
        
f.close()

tape={0:0}
loc=0
current_state=begin_state
for n in range(0,nsteps):
    current_value=0
    if loc in tape:
        current_value=tape[loc]
    key=(current_state,current_value)
    (write_value,move,current_state)=instr[key]
    tape[loc]=write_value
    loc+=move
    
    
p1=0
for loc in tape:
    if tape[loc]==1:
        p1+=1
print("Part 1",p1)
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))