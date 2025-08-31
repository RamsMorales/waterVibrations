import os
import os.path
import matplotlib.pyplot as plt
import math
import copy
import time as ti



def main():
    start_time = ti.time()
    data_folder = os.path.join("ONCALPLT") 
    file_input = "coord_PyAc_mixsol.xvg"
    #Collecting The input data
    data_file = os.path.join(data_folder, file_input)
    coordlist = open(data_file).read().split()    
    #print(coordlist) #Previous step worked 
    FT = float(input("How much time passes between frames? "))
    index_pos_list = [ i for i in range(len(coordlist)) if coordlist[i] == 'legend' ]
    #print("legend is found at the following index positions:",index_pos_list)
    spgeo = index_pos_list[-1]
    # print(len(index_pos_list))

    #Auto-generating starting positions for each matrix
    
    # print(spgeo)
    s = int(spgeo) + 4
    sp = int(spgeo) + 5
    # print(coordlist[sp]) 

    a = (len(index_pos_list) - 5)//3 #takes the number of legend because prop to number of atoms *3 / 5 leaves int val
      
    #This part Just collects everything and automatically sets starting positions for the first X of each atom involved 
    Box_Sidelength = float(input("What is the sidelength of the box for this system? "))
    N_Count = int(input("How many nitrogens are there? "))
    
    #defining my matrix step for any number of atoms (not sure if it works for an infinite number of columns)
    run = (3*a)+1
    # print(run)
    #Two list with all of the N pos and O pos 
    N_Pos = []
    O_Pos = []
    #Defines the starting position for the first X of each atom in the system that we have collected
    N_Sartlist = []
    O_Sartlist = []
    for i in range(0, N_Count):
       N_Sartlist.append(sp + 3*i)
    for i in range(N_Count, a):
        O_Sartlist.append(sp + 3*i)
    #runs Extract which pulls all of the coordinate data at each frame for one atom depending on the starting position     
    for i in N_Sartlist:
        X = Extract(i,coordlist,run)
        N_Pos.append(X)
        
    for i in O_Sartlist:
        X = Extract(i,coordlist,run)
        O_Pos.append(X)

    Modded_Ns = Periodic_Boundary_Adjustment(N_Pos, Box_Sidelength)
    Final_R_List = []
    for atom in range(0,len(O_Pos)):
        MinOxygenDistances = Minimization(O_Pos[atom],N_Pos,Modded_Ns)
        Final_R_List.append(MinOxygenDistances)
        
    for i in Final_R_List:
        i = Condense(i, float("inf"))
        
    t = []
    for j in range(s,len(coordlist),run):
        t.append(float(coordlist[j]))
        
    Plotting(t, Final_R_List)
    for i in Final_R_List:
        Dimer_Count(i,FT)
        
    #os.system('say "Program Complete!"')
    
    print("Elapsed time = ", ti.time()-start_time)
    
def Minimization(O,N_Pos,Modded_Ns):

    #OxygenDistances = [[] for i in range(2)]
    AllOxygens = [[] for i in range(0,len(N_Pos)*27+len(N_Pos))]
    OxygenDistances = [0]*len(O)
      
    #for O_Pos number 1
    cnt=0
    for N in N_Pos:
        for i in range(0,len(O), 3):
          #  for j in range(0,len(N_Pos[0])-5, 3):
           # debugVar1=len(O_Pos[0])-5
           # debugVar2=len(N_Pos[0])-5
#   Dist = Distance_Form_Calc(Modded_Ns[j], O_Pos[0][i], Modded_Ns[j+1], O_Pos[0][i+1], Modded_Ns[j+2], O_Pos[0][i+2])
           Current_Min = Distance_Form_Calc(N[i], O[i], N[i+1], O[i+1], N[i+2], O[i+2])
           OxygenDistances[i] = Current_Min
        AllOxygens[cnt] = copy.deepcopy(OxygenDistances)
        cnt+=1
                
        
    for N in Modded_Ns:
        for i in range(0,len(N_Pos[0]), 3):

            #Current_Min = Distance_Form_Calc(N[j], O_Pos[0][i], N[j+1], O_Pos[0][i+1], N[j+2], O_Pos[0][i+2])
           if(N != []):
               
               Current_Min = Distance_Form_Calc(N[i], O[i], N[i+1], O[i+1], N[i+2], O[i+2])
               OxygenDistances[i] = Current_Min
            #if Dist<OxygenDistances[i]:
            #    OxygenDistances[i] = Dist

            #if Current_Min<0.4:
            #    OxygenDimerList1[i] = True;
            #else:
            #    OxygenDimerList1[i] = False;
        AllOxygens[cnt] = copy.deepcopy(OxygenDistances)
        cnt+=1
    
    # newctr = 0
    MinOxygenDistances = [float("inf")]*len(N_Pos[0])
    for i in range(0,len(AllOxygens)):
        for j in range(0,len(N_Pos[0]),3):
            Temp_Min = AllOxygens[i][j]
            if MinOxygenDistances[j] > Temp_Min:
                MinOxygenDistances[j] = Temp_Min 
    return MinOxygenDistances

        
def Periodic_Boundary_Adjustment(N_Pos,Box_Sidelength):
    '''
    Takes in the list of all of the Nitrogen positions and then changes them according to 
    the given list of modifications for each atom at each position.  

    Returns
    -------
    A list with the modifications.
    '''
    PBC = [[0,0,0],[1,0,0],[-1,0,0],
           [0,0,1],[1,0,1],[-1,0,1],
           [0,0,-1],[1,0,-1],[-1,0,-1],
           [0,1,0],[1,1,0],[-1,1,0],
           [0,1,1],[1,1,1],[-1,1,1],
           [0,1,-1],[1,1,-1],[-1,1,-1],
           [0,-1,0],[1,-1,0],[-1,-1,0],
           [0,-1,1],[1,-1,1],[-1,-1,1],
           [0,-1,-1],[1,-1,-1],[-1,-1,-1]]

    # for i in range(0,len(PBC)):
    #     for j in range(0,len(PBC[i])):
    #         if j == 1:
    #             Add(i,j)
    #         elif j == -1:
    #             Subtract(i,j)
    Modded_Ns = [[] for i in range(len(N_Pos)*27)]
    #Modded_Ns = [] for i in range(len(N_Pos)*27)
    p = 0
    c = 0

    for N in N_Pos:
        for c in PBC:
            #Xs
            if(c[0] == 1):
                Modded_Ns[p] = copy.deepcopy(N)
                for i in range(0, len(N), 3):
                    Modded_Ns[p][i] = N[i] + Box_Sidelength
#                p+=1
            if(c[0] == -1):
                Modded_Ns[p] = copy.deepcopy(N)
                for i in range(0, len(N), 3):
                    Modded_Ns[p][i] = N[i] - Box_Sidelength
                    #N[i] = N[i] - Box_Sidelength
 #               p+=1
            #Ys
            if(c[1] == 1):
               Modded_Ns[p] = copy.deepcopy(N)
               for i in range(1, len(N), 3):
                   Modded_Ns[p][i] = N[i] + Box_Sidelength
                   #N[i] = N[i] - Box_Sidelength
            #               p+=1
            
            if(c[1] == -1):
                Modded_Ns[p] = copy.deepcopy(N)
                for i in range(1, len(N), 3):
                    Modded_Ns[p][i] = N[i] - Box_Sidelength
                    #N[i] = N[i] - Box_Sidelength
          #      p+=1
            #Zs
            if(c[2] == 1):
                Modded_Ns[p] = copy.deepcopy(N)
                for i in range(2, len(N), 3):
                    Modded_Ns[p][i] = N[i] + Box_Sidelength
                    #N[i] = N[i] + Box_Sidelength
         #       p+=1
            if(c[2] == -1):
                Modded_Ns[p] = copy.deepcopy(N)
                for i in range(2, len(N), 3):
                    Modded_Ns[p][i] = N[i] - Box_Sidelength
                    #N[i] = N[i] - Box_Sidelength            
            p+=1

    return Modded_Ns
    
def Plotting(t,R):
    for i in R:
        plt.plot(t,i,'o')
    plt.ylim(top=0.3)
    plt.xlabel("Timestep in picoseconds")
    plt.ylabel("O-N Distance in nm")
    plt.grid()
    plt.show()


def Dimer_Count(R,FT):
    counter = 0
    count = 0
    dimertimelist = []
    AVG = 1
    for i in range(0,len(R)):
        if R[i] <= 0.3:
            counter += 1
    for i in range(0,len(R)-1):
        if R[i] <= 0.3:
            if R[i+1] <= 0.3:
                count += 1
        else:
            dimertimelist.append(count)
            count = 0
    dimertimelist = [i for i in dimertimelist if i != 0]
    if len(dimertimelist) > 0:
        AVG = sum(dimertimelist)/len(dimertimelist)
        print("Average time spent as a dimer is ",AVG * FT)
    else:
        print("Average time spent as a dimer is ", AVG * FT )
    
    print((counter/len(R))*100, "% of time spent as dimer")
        
    
def Distance_Form_Calc(x2,x1,y2,y1,z2,z1):
    R = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
    return R

def Extract(sp,coordlist,run):
    Mat1 = []
    for j in range(sp,len(coordlist),run):
        Mat1.append(float(coordlist[j]))
        Mat1.append(float(coordlist[j+1]))
        Mat1.append(float(coordlist[j+2]))
    return Mat1

def Condense(myList,valueToBeRemoved):
    try:
        while True:
            myList.remove(valueToBeRemoved)
    except ValueError:
        pass
     
    return myList       

if __name__ == "__main__":
    main()

