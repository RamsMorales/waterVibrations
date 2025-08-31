import os 
import numpy as np
import math

data_folder = os.path.join("geometryB")


def vecdirec(a):
    
    #Collecting The input data
    data_file = os.path.join(data_folder, "n.txt")
    nlist = lines_list = open(data_file).read().splitlines()
    

    data_file = os.path.join(data_folder, "x.txt")
    xlist = lines_list = open(data_file).read().splitlines()
    

    data_file = os.path.join(data_folder, "y.txt")
    ylist = lines_list = open(data_file).read().splitlines()
    

    data_file = os.path.join(data_folder, "z.txt")
    zlist = lines_list = open(data_file).read().splitlines()
    

    data_file = os.path.join(data_folder, "dx.txt")
    dxlist = lines_list = open(data_file).read().splitlines()
    

    data_file = os.path.join(data_folder, "dy.txt")
    dylist = lines_list = open(data_file).read().splitlines()
    
    
    data_file = os.path.join(data_folder, "dz.txt")
    dzlist = lines_list = open(data_file).read().splitlines()
    
    
    #get the correct O and H
    #get base geo first
    base_geo = []
    for i in range(0,a):
        base_geo.append(nlist[i])
        base_geo.append(xlist[i])
        base_geo.append(ylist[i])
        base_geo.append(zlist[i])
        
    vib_geo = []
    for i in range(0,a):
        vib_geo.append(nlist[i])
        vib_geo.append((float(xlist[i]) + float(dxlist[i]))) 
        vib_geo.append((float(ylist[i]) + float(dylist[i]))) 
        vib_geo.append((float(zlist[i]) + float(dzlist[i]))) 
        
    vib = []
    for i in range(0,a):
        vib.append(nlist[i])
        vib.append(float(dxlist[i])) 
        vib.append(float(dylist[i])) 
        vib.append(float(dzlist[i])) 
        
        
    #Selecting target non-H atom
    tag = input("Enter the target atom that is vibrating that is not a H. Make sure it is uppercase: ")
    
    #condition 1: target non-H atom is moving around the most compared to other atoms like itself
    rlist = []
    rindlist = []
    for i in base_geo:
        if i == tag:
            p = base_geo.index(i)
            rindlist.append(p)
            r = math.sqrt((float(base_geo[p+1]) - vib_geo[p+1])^2 + (float(base_geo[p+2]) - vib_geo[p+2])^2 + (float(base_geo[p+3]) - vib_geo[p+3])^2)
            rlist.append(r)
        else:
            continue
    
    #making the selection 
    tmopos = rlist.index(max(rlist))
    
    xo = base_geo[rindlist[tmopos]+1]  
    dxo = vib[rindlist[tmopos]+1]
    yo = base_geo[rindlist[tmopos]+2]  
    dyo = vib[rindlist[tmopos]+2]
    zo = base_geo[rindlist[tmopos]+3]  
    dzo = vib[rindlist[tmopos]+3]
    
    #selecting the target h atom
    tagh = "H"
    
    #condition 1: target h atom is no more than 1.1 angstroms away from target non-H atom
    rlisth = []
    rindlisth = []
    for i in base_geo:
        if i == tagh:
            p = base_geo.index(i)
            rindlisth.append(p)
            r = math.sqrt((xo - vib_geo[p+1])^2 + (yo - vib_geo[p+2])^2 + (zo - vib_geo[p+3])^2)
            rlisth.append(r)
        else:
            continue
    
    #making the selection 
    tmhpos = rlisth.index(min(rlisth))
    
    xh = base_geo[rindlist[tmhpos]+1]  
    dxh = vib[rindlist[tmhpos]+1]
    yh = base_geo[rindlist[tmhpos]+2]  
    dyh = vib[rindlist[tmhpos]+2]
    zh = base_geo[rindlist[tmhpos]+3]  
    dzh = vib[rindlist[tmhpos]+3]
    
    
    #Change logic 
    c = [0, 0.01]
    
    r1 = math.sqrt(((xo + dxo*c[0])-(xh + dxh*c[0]))^2 + ((yo + dyo*c[0])-(yh + dyh*c[0]))^2 + ((zo + dzo*c[0])-(zh + dzh*c[0]))^2)
    r2 = math.sqrt(((xo + dxo*c[1])-(xh + dxh*c[1]))^2 + ((yo + dyo*c[1])-(yh + dyh*c[1]))^2 + ((zo + dzo*c[1])-(zh + dzh*c[1]))^2)
    
    
    if r2 > r1:
        cmul = 1
        
    elif r1 < r2:
        cmul = -1
    print(cmul)
    #return cmul    
vecdirec()    