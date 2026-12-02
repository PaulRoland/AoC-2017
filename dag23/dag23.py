# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024

@author: Paul
"""

import time
start_time = time.time_ns()

def follow_instr_1(reg,cur_instr,instructions):
    count=0
    while cur_instr<len(instructions):
        #print(cur_instr,instructions[cur_instr])       

            
        values=instructions[cur_instr]
        #print(values)
        if len(values)==3:
            if values[2].isalpha():
                n=reg[values[2]]
            else:
                n=int(values[2])
            
        instr=values[0]
                
        if instr=='set':
            reg[values[1]]=n
        elif instr=='add':
            reg[values[1]]=reg[values[1]]+n   
        elif instr=='sub':
            reg[values[1]]=reg[values[1]]-n  
        elif instr=='mul':
            count+=1
            reg[values[1]]=reg[values[1]]*n
            
        elif instr=='mod':
            reg[values[1]]=reg[values[1]]%n
        elif instr=='jgz':
            if reg[values[1]]>0:
                cur_instr+=n  
                continue
        elif instr=='jnz':

            #print(reg)
            if values[1].isalpha():
                comp=reg[values[1]]
            else:
                comp=int(values[1])

            if comp!=0:
                cur_instr+=n  
                continue
        cur_instr+=1    
    
    return count
 


f = open("input.txt", "r")
reg=dict()
instructions=list()
for i,line in enumerate(f):
    line=line.replace('\n','')
    values=line.split(' ')
    instructions.append(values)
    if values[1].isnumeric():
        continue
    if values[1] in reg:
        continue
    else:
        reg[values[1]]=0           
f.close()
print("Part 1",follow_instr_1(reg,0,instructions))


#Zie excel document voor kleuren van de loops
#Laatste vergelijking vergelijkt instr 26,27,28. vergelijkt b-c=0
#b=106500
#c=65*100+100000+17000 (gezet in regels 0,1,5,6,7)
#Zolang er niet wordt voldaan komt er 17 bij b op (instructie 30)
#b=106500 + 17*ngeel  (ngeel is aantal keer grootste loop)
#106500+17ngeel = 123500 => ngeel =1000 mainloops
#
#Een-na-grootste loop gaat rond totdat 2+ngroen = b 
#2+ngroen = 106500+17ngeel
#Hierin gaat de kleinste loop rond totdat 2+nrood =b
#2+nrood = 106500+17ngeel
#In deze kleine loop zit een check
#de waarde f gaat hierin op nul als voldaan wordt aan d*e=b ofwel
#(2+ngroen)*(2+nrood)==(106500+17ngeel)
#dat is dus het geval als (106500+17ngeel) deelbaar is door (2+ngroen)
#en (106500+17ngeel)/(2+ngroen) >=2 (want nrood gaat van 0 tot en met hoog genoeg)

#Als ergens (2+ngroen)*(2+nrood)==(106500+17ngeel) ==> f=0
#als f==0 in de main loop telt hij 1 op bij h
#ga door tot alle mainloops gedaan zijn
p2=0
#p2_rounds=0
for i in range(0,1000+1):
    b=106500+17*i
    #p2_rounds+=b*b
    for ngroen in range(0,int(b**0.5)+1):
        if b%(2+ngroen)==0 and b//(2+ngroen)>1:
            p2+=1
            break

print("Part 2",p2)
#print("(aantal kleine loops in machine):",p2_rounds)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
