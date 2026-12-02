# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def knot_hash(key):
    nums=list()
    for s in key:
        nums.append(ord(s))
        
    cur_pos=0
    skip_size=0
    elements=list(range(0,256))
    for repeat in range(0,64):
        for length in nums:
            elements=reverse(elements,cur_pos,length)
            cur_pos+=length+skip_size
            skip_size+=1
            
    #from sparse to dense
    sparse=elements
    dense=list()
    for i in range(0,16):
        start=sparse[i*16]
        for j in range(1,16):
            start=start^sparse[i*16+j]
        dense.append(start)
    output=''
    for val in dense:
        output+=str(hex(val))[2:].zfill(2)
    return elements
    

def reverse(elements,cur_pos,length):
    temp_list=[a for a in elements]
    for i in range(0,length):
        temp_list[(cur_pos+i)%len(elements)]=elements[(cur_pos+length-i-1)%len(elements)]
    return temp_list
         
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('\n','')
    nums=[int(d) for d in line.split(',')]

f.close()
  
elements=list(range(0,256))

cur_pos=0
skip_size=0
for length in nums:
    elements=reverse(elements,cur_pos,length)
    cur_pos+=length+skip_size
    skip_size+=1
print("Part 1",elements[0]*elements[1])



line='AoC 2017'
input_ascii=list()   
for s in line:
    input_ascii.append(ord(s))
input_ascii.extend([17, 31, 73, 47, 23])
nums=input_ascii


cur_pos=0
skip_size=0
elements=list(range(0,256))
for repeat in range(0,64):
    for length in nums:
        elements=reverse(elements,cur_pos,length)
        cur_pos+=length+skip_size
        skip_size+=1



#from sparse to dense
sparse=elements
dense=list()
for i in range(0,16):
    start=sparse[i*16]
    for j in range(1,16):
        start=start^sparse[i*16+j]
    dense.append(start)
p2=''
for val in dense:
    p2+=str(hex(val))[2:].zfill(2)

print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))