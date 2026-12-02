# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def find_cable_strong(start,ids_had,strength):
    global p1
    if strength>p1:
        p1=strength
    
    for [c_id,c_term,c_strength] in cables[start]:
        if c_id in ids_had:
            continue
        new_ids_had=list(ids_had)
        new_ids_had.append(c_id)
        find_cable_strong(c_term,new_ids_had,strength+c_strength)

def find_cable_long(start,ids_had,strength):
    global p2,p2strength
    if len(ids_had)>=p2:
        p2=len(ids_had)
        p2_list.append([p2,strength])
        
    
    for [c_id,c_term,c_strength] in cables[start]:
        if c_id in ids_had:
            continue
        new_ids_had=list(ids_had)
        new_ids_had.append(c_id)
        find_cable_long(c_term,new_ids_had,strength+c_strength)
        
f = open("input.txt", "r")
cables=dict()

for i,line in enumerate(f):
    line=line.replace('\n','')
    c1,c2=(int(d) for d in line.split('/'))
    
    if c1 in cables:
        cables[c1].append([i,c2,c1+c2])
    else:
        cables[c1]=[[i,c2,c1+c2]]
        
    if c1==c2:
        continue
    
    if c2 in cables:
        cables[c2].append([i,c1,c1+c2])
    else:
        cables[c2]=[[i,c1,c1+c2]]  

f.close()

p1=0
find_cable_strong(0,[],0)
p2=0
p2_list=list()
find_cable_long(0,[],0)
p2_list.sort(reverse=True)
print("Part 1",p1)
print("Part 2",p2_list[0][1])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))