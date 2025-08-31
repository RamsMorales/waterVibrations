#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr  7 11:49:08 2023

@author: ramsonmunoz
Takes in the .gjf of SCF PE SCAN and its corresponding .log file to plot energy vs bond length
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rc,rcParams

Target1 = "2659_water_5.log"
Target2 = "2667_acetonitrile_6.log"
Target3 = "2714_dichloromethane_1.log"
def Convert(LST):
    for i in range(0,len(LST)):
        LST[i] = LST[i][1:-1].split()
        for j in range(0,len(LST[i])):
            LST[i][j] = float(LST[i][j])     
    return np.array(LST)

def Extract(Target):
    ## Pull energies from file
    E_list = []
    myfile = open(Target, "r")
    for line in myfile:
        if line.startswith(" SCF"): 
            tmp = line.split(" ")
            E_list.append(float(tmp[7]))
        else:
            continue
    myfile.close()  
    
    ## Scale Engergies
    GRND_NDX = E_list.index(min(E_list))
    EMinArr = np.repeat(min(E_list),len(E_list))
    X = np.ones(len(E_list))
    E_list = np.array(E_list)
    E_list = (E_list - EMinArr)*219474
    
    
    ##Get our dQ Value for X axis
    gjf_file = Target[0:-3] + "gjf"
    binlst = [] 
    minengeo = []
    with open(gjf_file, "r") as f:
        lines = f.readlines()
        for line in lines:
            if " Job number= " in line:
                binlst.append(lines[lines.index(line):lines.index(line)+22])
            # elif " Job number= " + str(GRND_NDX) in line:
            #     minengeo.append(lines[lines.index(line):lines.index(line)+22])
    
    
    dQ_Geo = []    
    for i in binlst:          
        dQ_Geo.append(Convert(i[3:len(binlst[0])]))
                      
    #GRND_Geo = Convert(minengeo[0][3:len(minengeo[0])])
    O_index = -2
    H_index = -1
    
    bondlengths = []
    for i in range(0,len(dQ_Geo)):
        bondlengths.append(np.linalg.norm((dQ_Geo[i][O_index]-dQ_Geo[i][H_index])))
        
    bondlengths =np.array(bondlengths) *100
    return E_list,bondlengths


# dQ = bondlengths[0] - bondlengths[1]

# ## Make X axis scaling by dQ
# for i in range(0,GRND_NDX):
#     X[i] = X[i] - (i+1)*dQ
# for i in range(GRND_NDX+1,len(X)):
#     X[i] += (i-GRND_NDX)*dQ

# ##Plotting
# X = np.sort(X)   
# Y = E_list
# # Set the figure size
# #plt.rcParams["figure.figsize"] = [7.50, 3.50]
Y1,X1 = Extract(Target1)
Y2,X2 = Extract(Target2)
Y3,X3 = Extract(Target3)
plt.rcParams["figure.autolayout"] = True
line1 = plt.plot(X1,Y1, linewidth=3, Label="Py_AC_WATER")
line2 = plt.plot(X2,Y2, linewidth=3, Label='Py_AC_ACETONITRILE' )
line3 = plt.plot(X3,Y3, linewidth=3, Label='Py_AC_DCM')
plt.xticks(fontsize=20,fontweight= "bold")
plt.yticks(fontsize=20,fontweight= "bold")
plt.xlabel("O-H Bond Length (pm) ",fontsize=18,fontweight= "bold")
plt.ylabel("Energy in ($\mathregular{cm^{-1}}$)",fontsize=18,fontweight= "bold")
plt.legend(handles=[line1, line2, line3])


plt.show()
    
    


        