# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

def balanced(disc):
    supports = tower[disc][1]
    weights=list()
    offset=0
    if len(supports)==0:
        return tower[disc][0]

    for new_disc in supports:
        weights.append(balanced(new_disc))
    
    good_weight=0
    for weight,supported_disc in zip(weights,supports):
        if weights.count(weight)==1:
            unbalanced_weight=weight
            unbalanced_disc=supported_disc
        else:
            good_weight=weight
        
    if len(set(weights)) != 1:
        print(disc,"unbalanced",weights)
        print(unbalanced_weight,unbalanced_disc)
        print("offset",weight-good_weight)
        print(unbalanced_disc,"was",tower[unbalanced_disc][0],"needs to be",tower[unbalanced_disc][0]-weight+good_weight)
        offset=good_weight-weight
        
    return tower[disc][0]+sum(weights)+offset


import time
start_time = time.time_ns()

f = open("input.txt", "r")
tower=dict()

discs_held=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('-> ','').replace('\n','').replace(',','')
    data=line.split(' ')
    tower[data[0]]=[int(data[1]),data[2:]]
    discs_held.extend(data[2:])
    
    
f.close()

for disc in tower:
    if disc not in discs_held:
        bottom_disc=disc
        break

print("Part 1",bottom_disc)
print("Part 2",balanced(bottom_disc))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))