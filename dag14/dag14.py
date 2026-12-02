# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def analyse_areas(grid,skip=[],crossing=False):
    #find areas on a map
    #if something needs to be skipped you can pass it as ['0'] or ['0','1'] i.e.
    r,c=[0,0]
    visited=dict()
    summary=dict()
    
    group_number=0
    dirs=[[1,0],[0,1],[-1,0],[0,-1]]
    sides=0
    max_r=len(grid)
    max_c=len(grid[0])
    
    for r in range(0,max_r):
        for c in range(0,max_c):
            key_loc=str(r)+','+str(c)
            #Set comparison mark
            mark=grid[r][c]
            if mark in skip:
                continue
            if key_loc in visited:
                continue

            visited[key_loc]=group_number
            visited_local={key_loc}
            perimeter=0
            perimeter_data=dict()
            #Crawl from the starting point
            stack=[[r,c]]
            while stack:
                [cr,cc]=stack.pop()
                for dr in dirs:
                    new_r=cr+dr[0]
                    new_c=cc+dr[1]
                   
                    if new_r<0 or new_r>=max_r or new_c<0 or new_c>=max_c:
                        perimeter_data[str(0.5*new_r+0.5*cr)+'_'+str(0.5*new_c+0.5*cc)]=(new_r==cr)
                        perimeter+=1
                        continue
                    
                    key_new=str(new_r)+','+str(new_c)
                    if grid[new_r][new_c]!=mark:
                        perimeter+=1
                        perimeter_data[str(0.5*new_r+0.5*cr)+'_'+str(0.5*new_c+0.5*cc)]=(new_r==cr)
                        continue
                    
                    if key_new in visited:
                        continue
                    
                    visited[key_new]=group_number
                    visited_local.add(key_new)
                    stack.append([new_r,new_c])
            
            #Not only perimeter, but also number of sides, see 2024/day12
            perim_visited=set()
            sides=0
            dirs2=[[0,1],[1,0]]
            
            for perim in perimeter_data:
                if perim in perim_visited:
                    continue
                perim_visited.add(perim)
                sides+=1
                
                pr,pc=[float(f) for f in perim.split('_')]
                pd=perimeter_data[perim]
                while True:
                    #crossing of two perimeters permitted?
                    pos_cross=str(pr+0.5)+'_'+str(pc+0.5)
                    if pos_cross in perimeter_data and crossing==False:
                        break
                    
                    pr+=dirs2[pd][0]
                    pc+=dirs2[pd][1]
                    new_perim_key=str(pr)+'_'+str(pc)
                    
                    if new_perim_key in perim_visited:
                        #Deze kant was eigenlijk al eens geanalyseerd
                        sides-=1
                        #print("joe")
                        break
                    perim_visited.add(new_perim_key)
                    if new_perim_key not in perimeter_data:
                        break
                    
            summary[group_number]=[mark,len(visited_local),perimeter,sides,visited_local]
            print([mark,len(visited_local),perimeter,sides])
            group_number+=1
            
    #returns group_number: mark,area, perimeter,sides cells in scope
    return summary


def reverse(elements,cur_pos,length):
    temp_list=[a for a in elements]
    for i in range(0,length):
        temp_list[(cur_pos+i)%len(elements)]=elements[(cur_pos+length-i-1)%len(elements)]
    return temp_list

def knot_hash(key):
    nums=list()
    for s in key:
        nums.append(ord(s))
    nums.extend([17, 31, 73, 47, 23])
    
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
        #output+=str(bin(val))[2:].zfill(4)
    real_output=''
    for s in output:
        if s in ['a','b','c','d','e','f']:
            character=ord(s)-87
        else:
            character=int(s)
            
        #print(s,str(bin(character))[2:].zfill(4))
        real_output+=str(bin(character))[2:].zfill(4)
        
    return real_output


key='vbqugkhl'
#key='flqrgnkx'

total=0
total_output=list()
for row in range(0,128):
    hash_in=key+'-'+str(row)
    output=knot_hash(hash_in)
    
    total+=sum([int(d) for d in output ])
    total_output.append(output)
    print(output,total)


part2=analyse_areas(total_output,['0'])
        
        
print("Part 1",total)
print("Part 2",len(part2))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))