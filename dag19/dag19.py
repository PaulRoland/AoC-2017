# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
grid=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    grid.append(line)
    
f.close()

print(grid)
sr=0
sc=grid[sr].find('|')
dirs=[[1,0],[0,-1],[-1,0],[0,1]]
cur_dir=0

p1=''
p2=0

allowed_dirs={
    '+':[[1,0],[0,-1],[-1,0],[0,1]],
    '-':[[0,-1],[0,1]],
    '|':[[1,0],[-1,0]],
    'J':[[0,-1],[-1,0]],
    'F':[[1,0],[0,1]],
    'L':[[-1,0],[0,1]],
    '7':[[0,-1],[1,0]]}

while True:
    #print(sr,sc)
    p2+=1
    s=grid[sr][sc]
    if s=='|' or s=='-':
        sr+=dirs[cur_dir][0]
        sc+=dirs[cur_dir][1]
        continue
    
    elif s=='+':
        for new_dir,[dr,dc] in enumerate(dirs):
            #Ga niet richting een spatie
            if grid[sr+dr][sc+dc]==' ':
                continue
            #Ga niet in dezelfde richting terug
            if dr==-dirs[cur_dir][0] and dc==-dirs[cur_dir][1]:
                continue
            
            cur_dir=new_dir
            sr+=dirs[cur_dir][0]
            sc+=dirs[cur_dir][1]
            continue            

    elif s==' ':
        break
    else:
        p1+=s
        sr+=dirs[cur_dir][0]
        sc+=dirs[cur_dir][1]
        continue
    
print("Part 1",p1)
print("Part 2",p2-1)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))