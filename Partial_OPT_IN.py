'''
This code generates the Partial optimization input file for Gaussian from the Gromacs MD simmulation
'''

import os.path
def main():
    job = "test" #str(input("What do you want the file to be called? "))
    
    data_folder = os.path.join("ONCALPLT") 
    file_input = "coord_PyAc_sol_fm.xvg"
    AtomsIn_File = "InputAtoms"
    #Collecting The input data
    data_file = os.path.join(data_folder, file_input)
    Atom_file = os.path.join(data_folder, AtomsIn_File)
    coordlist = open(data_file).read().split() 
    
    Atomlist = open(Atom_file).read().split("\n")
    Atom_Count = len(Atomlist)
    
    index_pos_list = [ i for i in range(len(coordlist)) if coordlist[i] == 'legend' ]
     #print("legend is found at the following index positions:",index_pos_list)
    spgeo = index_pos_list[-1]
     # print(len(index_pos_list)) 
     
     # print(spgeo)
    s = int(spgeo) + 4
    sp = int(spgeo) + 5
     # print(coordlist[sp]) 
    a = (len(index_pos_list) - 5)//3
    run = (3*a)+1
     
    t = []
    for j in range(s,len(coordlist),run):
        t.append(float(coordlist[j]))
    steps = len(t)
    Atom_Sartlist = []
    
    for i in range(0, Atom_Count):
       Atom_Sartlist.append(sp + 3*i)
    
    Atom_Geo =[]
    for i in Atom_Sartlist:   
       X = Extract(i, coordlist, run)
       Atom_Geo.append(X)

    
    Hpos = input("What is the number for the position of the H-bond participating hydrogen in the list: ")
        #Generating the file
    with open(job +".gjf", "w") as f:
        counter = 0
        for j in range (0,steps):
            if j != 0:
                f.write('\n')
                f.write('%s\n' % ('--Link1--'))
            f.write('%s\n' % ('%NProcShared=22'))
            f.write('%s\n' % ('%Mem=22GB'))
            f.write('%s\n' % ('# opt=(ReadOPt,MaxStep=10) freq b3lyp/6-311++g(d,p)'))
            f.write('\n')
            f.write('%s %s\t %s\t %s %s\n' % (" Job=",job, "Partial Optimization", "Step number=", j))
            f.write('\n')
            f.write('%s\n' % ('0 1')) #Change the zero if there is a charge in the molecule
            
            for i in range(0,len(Atomlist)):
                f.write('%s %s %s %s\n' % (Atomlist[i], Atom_Geo[i][counter],Atom_Geo[i][counter+1],Atom_Geo[i][counter+2]))
                    # Atom_Geo[i][p], Atom_Geo[i][p+1], Atom_Geo[i][p+2]
                    
            f.write('\n')
            f.write('%s %s %s\n' % ('noatoms',"atoms= ", Hpos))
            counter += 3



def Extract(sp,coordlist,run):
    Mat1 = []
    for j in range(sp,len(coordlist),run):
        Mat1.append(float(coordlist[j]))
        Mat1.append(float(coordlist[j+1]))
        Mat1.append(float(coordlist[j+2]))
    return Mat1     

if __name__  == "__main__":
    main()      