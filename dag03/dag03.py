# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import numpy as np
start_time = time.time_ns()


end = 347991
dirs=[[0,1],[-1,0],[0,-1],[1,0]]
r,c,cur_dir,turns=[0,0,0,0]
n=1


while n<end:
    length=(turns//2)+1
    for i in range(length):
        r+=dirs[cur_dir][0]
        c+=dirs[cur_dir][1]
        n+=1

        if n==end:
            print("Part 1",abs(r)+abs(c))
            break
    turns+=1
    cur_dir=(cur_dir+1)%4

r,c,cur_dir,turns=[0,0,0,0]
n=1
gmax=1000
offr=gmax//2
offc=gmax//2


grid=np.zeros((gmax,gmax),np.uint32)
grid[offr,offc]=1
while n<end:
    length=(turns//2)+1
    for i in range(length):
        r+=dirs[cur_dir][0]
        c+=dirs[cur_dir][1]
        n+=1
        in_range=grid[r+offr-1:r+offr+2,c+offc-1:c+offc+2]
        grid_sum=np.sum(in_range)
        grid[r+offr,c+offc]=grid_sum
        if grid_sum>end:
            print("Part 2",grid_sum)
            n=100000000
            break
    turns+=1
    cur_dir=(cur_dir+1)%4
    

print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))