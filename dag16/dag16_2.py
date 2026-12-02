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
f.close()
dance=line.split(',')

order=list()
order_d=dict()
for i in range(0,16):
    ltr=chr(ord('a')+i)
    order.append(ltr)
    order_d[ltr]=i

mem=dict()
order_list=list()
max_m=1000000000
for m in range(0,120):
    for instr in dance:
        if instr[0]=='x':
            ind1,ind2=[int(d) for d in instr[1:].split('/')]
            temp=order[ind2]
            order[ind2]=order[ind1]
            order[ind1]=temp
        if instr[0]=='s':
            n=int(instr[1:])
            order=order[-n:]+order[:-n]
        if instr[0]=='p':
            l1,l2=[d for d in instr[1:].split('/')]
            ind1=order.index(l1)
            ind2=order.index(l2)
            temp=order[ind2]
            order[ind2]=order[ind1]
            order[ind1]=temp
    
    string_order=''.join(order)
    order_list.append(string_order)
    if string_order in mem:
        mem[string_order].append(m)
    else:
        mem[string_order]=[m]

print("Part 1",order_list[0])
print("Part 2",order_list[(max_m-1)%len(mem)])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))