# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")
particles=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    line=line.replace('p<','').replace('>, v<',',').replace('>, a<',',')
    #print(line)
    output = ([int(d) for d in line[:-1].split(',')])
    particles.append(output)
f.close()

mindist=10**99
t=1000000
cur=0
counter=0
for [x,y,z,vx,vy,vz,ax,ay,az] in particles:
    end_x=x+vx*t+0.5*ax*t**2
    end_y=y+vy*t+0.5*ay*t**2
    end_z=z+vz*t+0.5*az*t**2
    dist=abs(end_x)+abs(end_y)+abs(end_z)
    if dist<mindist:
        cur=counter
        mindist=dist
    counter+=1
print("Part 1",cur)


collissions=0
eps=0.3
col_list=list()
for p1,[x1,y1,z1,vx1,vy1,vz1,ax1,ay1,az1] in enumerate(particles):
    for p2,[x2,y2,z2,vx2,vy2,vz2,ax2,ay2,az2] in enumerate(particles):
        if p1==p2:
            continue
        
        options=list()
        #
        #Solve x1+(vx1+0.5*ax1)*t+0.5*ax1*t**2 = x2+(vx2+0.5*ax2)*t+0.5*ax2*t**2
        if ax1!=ax2:
            a=0.5*(ax1-ax2)
            b=vx1-vx2+0.5*ax1-0.5*ax2
            c=x1-x2
            if b**2-4*a*c<0:
                continue
            options.append((-b+(b**2-4*a*c)**0.5)/(2*a))
            options.append((-b-(b**2-4*a*c)**0.5)/(2*a))
            
        elif ay1!=ay2:
            a=0.5*(ay1-ay2)
            b=vy1-vy2+0.5*ay1-0.5*ay2
            c=y1-y2
            if b**2-4*a*c<0:
                continue
            options.append((-b+(b**2-4*a*c)**0.5)/(2*a))
            options.append((-b-(b**2-4*a*c)**0.5)/(2*a))
        elif az1!=az2:
            a=0.5*(az1-az2)
            b=vz1-vz2+0.5*az1-0.5*az2
            c=z1-z2
            if b**2-4*a*c<0:
                continue
            options.append((-b+(b**2-4*a*c)**0.5)/(2*a))
            options.append((-b-(b**2-4*a*c)**0.5)/(2*a))
        else:
            #print("gemene edge case, allemaal dezelfde versnellingen")
            #x1+vx1*t=x2+vx2*t
            if vx1!=vx2:
                options.append((x1-x2)/(vx2-vx1))
            elif vy1!=vy2:
                options.append((y1-y2)/(vy2-vy1))
            elif vz1!=vz2:
                options.append((z1-z2)/(vz2-vz1))            
                
        for t in options:
            if t<0:
                #print("possible collision in the past")
                continue

            diff=t-round(t)
            t=round(t)

            #print("Possible collission",t)
            
            if x1+(vx1+0.5*ax1)*t+0.5*ax1*t**2==x2+(vx2+0.5*ax2)*t+0.5*ax2*t**2 and y1+(vy1+0.5*ay1)*t+0.5*ay1*t**2==y2+(vy2+0.5*ay2)*t+0.5*ay2*t**2 and z1+(vz1+0.5*az1)*t+0.5*az1*t**2==z2+(vz2+0.5*az2)*t+0.5*az2*t**2:
                col_list.append([t,p1,p2])
                print(p1,p2,t,diff)
                continue
        
    #check x y and z
        
col_list.sort()
print(col_list)

destroy=set()
t_prev=-1
to_destroy=[]
for t,p1,p2 in col_list:
    if t!=t_prev:
        
        for p in to_destroy:
            destroy.add(p)
        print(t_prev,to_destroy,len(destroy))
        to_destroy=[]
        t_prev=t
        
    if p1 in destroy:
        continue
    if p2 in destroy:
        continue
    to_destroy.append(p1)
    to_destroy.append(p2)
    
for p in to_destroy:
    destroy.add(p)
print(t_prev,to_destroy,len(destroy))



print("Part 2",len(particles)-len(destroy))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))