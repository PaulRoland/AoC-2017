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
    print(line)

f.close()

line=line.split(',')
dirs=set(line)
move_dict={'n':[-1,0],'ne':[-0.5,1],'nw':[-0.5,-1],
           's':[1,0],'se':[0.5,1],'sw':[0.5,-1]}
loc=[0,0]
dist=0
for step in line:
    loc[0]=loc[0]+move_dict[step][0]
    loc[1]=loc[1]+move_dict[step][1]
    steps=abs(loc[0])-abs(loc[1])/2+abs(loc[1])
    print(steps)
    dist=max(dist,steps)

print("Part 1",steps)
print("Part 2",dist)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))