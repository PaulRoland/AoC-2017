# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def mult(nums):
    for a in nums:
        for b in nums:
            if a==b: continue
            if a%b==0:
                return a//b
    
    

f = open("input.txt", "r")
p1=0
p2=0
for i,line in enumerate(f):
    line=line.replace('\n','')
    nums=[int(d) for d in line.split('\t')]
    print(nums)
    p1+=max(nums)-min(nums)
    p2+=mult(nums)
    

    
f.close()



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))