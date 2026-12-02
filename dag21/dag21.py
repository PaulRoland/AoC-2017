# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
import numpy as np
start_time = time.time_ns()

def array_key(array):
    array_key=''
    for row in array:
        for s in row:
            array_key+=str(s)
    return array_key


def flip_rot(array):
    options=[array_key(array)]
    options.append(array_key(np.rot90(array,1)))
    options.append(array_key(np.rot90(array,2)))    
    options.append(array_key(np.rot90(array,3)))    
    flipped=np.flipud(array)
    options.append(array_key(np.rot90(flipped,0)))
    options.append(array_key(np.rot90(flipped,1)))
    options.append(array_key(np.rot90(flipped,2)))    
    options.append(array_key(np.rot90(flipped,3)))

    options=list(set(options))
    return options    

def print_grid(grid):
    for row in grid:
        print(row.replace('1','#').replace('0','.'))


f = open("input.txt", "r")
book=dict()
for i,line in enumerate(f):
    line=line.replace('\n','').replace('.','0').replace('#','1')
    a,b=line.split(' => ')
    a=a.replace('/','')
    if len(a)>4:
        a_array=np.array([[int(a[0]),int(a[1]),int(a[2])],[int(a[3]),int(a[4]),int(a[5])],[int(a[6]),int(a[7]),int(a[8])]])
    else:
        a_array=np.array([[int(a[0]),int(a[1])],[int(a[2]),int(a[3])]])
    
    fliprot=flip_rot(a_array)
    for key in fliprot:
        book[key]=b.split('/')
    
f.close()

start=['010','001','111']
grid=start
counter=0
while True:
    new_grid=list()
    if len(grid)%2==0:
        for r in range(0,len(grid),2):
            new_grid_lines=['','','']
            for c in range(0,len(grid),2):
                comp_string=grid[r][c:c+2]+grid[r+1][c:c+2]
                answer=book[comp_string]
                for ind,stukje in enumerate(answer):
                    new_grid_lines[ind]+=stukje
            new_grid.extend(new_grid_lines)

    elif len(grid)%3==0:
        for r in range(0,len(grid),3):
            new_grid_lines=['','','','']
            for c in range(0,len(grid),3):
                comp_string=grid[r][c:c+3]+grid[r+1][c:c+3]+grid[r+2][c:c+3]
                answer=book[comp_string]
                for ind,stukje in enumerate(answer):
                    new_grid_lines[ind]+=stukje
            new_grid.extend(new_grid_lines)
                    

    grid=new_grid
    counter+=1
    if counter==5:
        p1=0
        for row in grid:
            p1+=row.count('1')    
    if counter==18:
        p2=0
        for row in grid:
            p2+=row.count('1')          
        break


print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))