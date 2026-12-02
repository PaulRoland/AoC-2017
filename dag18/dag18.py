# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def follow_instr_1(reg,cur_instr,instructions):
    last_sound=''
    while True:
        values=instructions[cur_instr]
        if len(values)==3:
            if values[2].isalpha():
                n=reg[values[2]]
            else:
                n=int(values[2])
            
        instr=values[0]
                
        if instr=='snd':
            last_sound=reg[values[1]]
        elif instr=='set':
            reg[values[1]]=n
        elif instr=='add':
            reg[values[1]]=reg[values[1]]+n   
        elif instr=='mul':
            reg[values[1]]=reg[values[1]]*n
        elif instr=='mod':
            reg[values[1]]=reg[values[1]]%n
        elif instr=='rcv':
            if reg[values[1]]>0:
                return last_sound
        elif instr=='jgz':
            if reg[values[1]]>0:
                cur_instr+=n  
                continue
        cur_instr+=1    

def follow_instr_2(reg,cur_instr,instructions,send_que,output_que,que_index):
    while True:
        values=instructions[cur_instr]
        if len(values)==3:
            if values[2].isalpha():
                n=reg[values[2]]
            else:
                n=int(values[2])
            
        instr=values[0]
                
        if instr=='snd':
            output_que.append(reg[values[1]])
        elif instr=='set':
            reg[values[1]]=n
        elif instr=='add':
            reg[values[1]]=reg[values[1]]+n   
        elif instr=='mul':
            reg[values[1]]=reg[values[1]]*n
        elif instr=='mod':
            reg[values[1]]=reg[values[1]]%n
        elif instr=='rcv':
            if len(send_que)>que_index:
                reg[values[1]]=send_que[que_index]
                que_index+=1
            else:
                return reg,cur_instr,output_que,que_index
                
                    
        elif instr=='jgz':
            comp=values[1]
            if comp.isalpha():
                comp=reg[values[1]]
            else:
                comp=int(values[1])
                
            if comp>0:
                cur_instr+=n  
                continue
        cur_instr+=1    


f = open("input.txt", "r")
reg=dict()
instructions=list()
for i,line in enumerate(f):
    line=line.replace('\n','')
    values=line.split(' ')
    instructions.append(values)
    if values[1].isnumeric():
        continue
    if values[1] in reg:
        continue
    else:
        reg[values[1]]=0           
f.close()

print("Part 1",follow_instr_1(reg,0,instructions))

reg1 = dict()
reg2 = dict()
for key in reg:
    reg1[key]=0
    reg2[key]=0
reg2['p']=1

cur_instr1=0
cur_instr2=0

output1=list()
output2=list()

n_1=0
n_2=0
while True:
    start=[n_1,n_2]
    reg1,cur_instr1,output1,n_1=follow_instr_2(reg1,cur_instr1,instructions,output2,output1,n_1)
    reg2,cur_instr2,output2,n_2=follow_instr_2(reg2,cur_instr2,instructions,output1,output2,n_2)

    if start==[n_1,n_2]:
        break
print("Part 2",len(output2))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
