# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    nums=[int(d) for d in line.split('\t')]
    
f.close()


situations=dict()
situations['_'.join([str(s) for s in nums])]=0
counter=0
while True:
    blocks=max(nums)
    ind=nums.index(blocks)
    nums[ind]=0
    counter+=1
    while blocks>0:
        ind=(ind+1)%len(nums)
        nums[ind]+=1
        blocks-=1
        
    current_situation='_'.join([str(s) for s in nums])
    print(current_situation)
    if current_situation in situations:
        break
    else:
        situations[current_situation]=counter
    
    



print("Part 1",counter)
print("Part 2",counter-situations[current_situation])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))