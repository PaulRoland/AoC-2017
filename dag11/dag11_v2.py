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

#move in directions qr (s)
#   r
#  __
# /  \
# \__/
#q    s=-q-r

move_dict={'n':[0,1],'ne':[-1,0],'nw':[1,1],
           's':[0,-1],'se':[-1,-1],'sw':[1,0]}
q,r=[0,0]
dist,max_dist=[0,0]
q1,r1=[0,0]
for step in line:
    q=q+move_dict[step][0]
    r=r+move_dict[step][1]
    
    dist=abs(q)+abs(r)
    max_dist=max(max_dist,dist)


print("Part 1",dist)
print("Part 2",max_dist)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))