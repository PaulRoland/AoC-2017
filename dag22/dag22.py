# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
infected=set()
infection_map=dict()
for r,line in enumerate(f):
    for c,s in enumerate(line):
        if s=='#':
            #Maak een set met alle locaties met een #
            infected.add((r,c))
            infection_map[(r,c)]=2 #0 clean, 1 weakend, 2 infected, 3 flagged
    
f.close()
sr,sc=r//2,c//2

dirs=((0,-1),(-1,0),(0,1),(1,0)) #0 left, 1 up, 2 right, 3 down
cur_dir=1

###############
#p1
nmax=10000
r,c=sr,sc
p1=0
for n in range(0,nmax):
    if (r,c) in infected:
        cur_dir=(cur_dir+1)%4
        infected.remove((r,c))
    else:
        cur_dir=(cur_dir-1)%4
        infected.add((r,c))
        p1+=1
    r+=dirs[cur_dir][0]
    c+=dirs[cur_dir][1]

###############
#p2
nmax=10000000
r,c=sr,sc
p2=0
rotate={0:-1,1:0,2:1,3:2} #rotation based on status of cell, 0 clean, 1 weakend, 2 infected, 3 flagged
cur_dir=1
for n in range(0,nmax):
    
    #Determine status of the cell, not in dict means clean
    status=0
    if (r,c) in infection_map:
        status=infection_map[(r,c)]
    cur_dir=(cur_dir+rotate[status])%4
    
    #Change status
    if status==1:
        #Count weakend going to infected
        p2+=1
    infection_map[(r,c)]=(status+1)%4

    r+=dirs[cur_dir][0]
    c+=dirs[cur_dir][1]    
        

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))