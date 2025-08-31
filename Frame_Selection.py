import os
import os.path
import numpy as np
import matplotlib.pyplot as plt

def main():
    data_folder = os.path.join("ONCALPLT") 
    #file_input = "coord_PyAc_sol.xvg"
    #file_input = "100ns_100fs_full.xvg"
    file_input = "pa_debug_TA_Full.xvg"
    
    atoms_input = "prd.gro"
    
    frame_input = "frames.dat"
    
    data_file = os.path.join(data_folder, file_input)
    frames_file = os.path.join(data_folder, frame_input)
    atoms_file = os.path.join(data_folder, atoms_input)
    
    bxl = 21
    
    job = file_input[:-4]
    job_file = job + ".gjf"
    
    # #purge_files = ["tempfile.txt",job_file]
    
    # for pfile in purge_files:
    #     if os.path.exists(pfile):
    #         os.remove(pfile)
        
    print("Writing File: ",job_file)
    
    
    #initlist = open(data_file).read().split("\n")
    Hpos = 8 #input("What is the number for the position of the H-bond participating hydrogen in the list: ")
    frames = open(frames_file).read().split("\n")
    
    for i in range(0,len(frames)-1):
       frames[i]= " " + str(int(float(frames[i]))) + "\t"
       #frames[i]= str(int(float(frames[i]))) + "\t"
       
    with open(atoms_file, "r") as af:
        at = []
        for line in af:
            temp = line.split()
            if len(temp) > 2:
                print(temp[1][0],temp[2])
                
            else:
                pass
                
            #at.append(temp[0])
        
        af.close()
    
    
    # with open(data_file, "r") as f:
    #     f_lines = f.readlines()
    #     i = 0
    #     while i < len(frames)-1:
    #         for line in f_lines:
    #             if line.startswith(frames[i]): 
    #                 coords = line.split()
    #                 #print(coords[1])
                   
    #                 with open("tempfile.txt", "a") as f_out:
    #                     counter = 1
                        

                            
    #                     for j in range(0,len(at)):
    #                         # f_out.write('%s %s %s %s\n' % (at[j], "{:.4f}".format(float(coords[counter])*10),"{:.4f}".format(float(coords[counter+1])*10),"{:.4f}".format(float(coords[counter+2])*10)))
    #                         f_out.write('%s %s %s %s\n' % (at[j], float(coords[counter])*10,float(coords[counter+1])*10,float(coords[counter+2])*10))
    #                         counter += 3    
                
                                    
    #                     f_out.write('\n')
                    
    #             else:
    #                 pass
    #         i+= 1
    # f.close()
    # f_out.close()
    
    # with open("tempfile.txt", "r") as file:
    #     fram_coord = []
    #     for line in file:
    #         if line.startswith(tuple(at)):
    #             fram_coord.append(line.split())
    #     fram_coord = np.asarray(fram_coord)
                       
    #     i = -1
    #     j = len(frames)-1
        
    #     a = fram_coord[:,0].reshape((1,j,i),order= "A")
    #     x = fram_coord[:,1].astype(float).reshape((j,i),order= "A")
    #     y = fram_coord[:,2].astype(float).reshape((j,i),order= "A")
    #     z = fram_coord[:,3].astype(float).reshape((j,i),order= "A")
        
    #     xrg = np.ptp(x,axis=1)
    #     yrg = np.ptp(y,axis=1)
    #     zrg = np.ptp(z,axis=1)
        
    #     rgmat = np.stack((xrg,yrg,zrg),axis=1)
    #     coormat = np.stack((x,y,z),axis = 0)
    #     tplist = np.where(rgmat > bxl/2)
    #     Q = list(zip(tplist[1],tplist[0]))
        

    #     for i in range(0,len(Q)):
    #         for j in range(0,1):
    #             for k in range(0,len(coormat[Q[i][j],Q[i][j+1],:])):
    #                 if coormat[Q[i][j],Q[i][j+1],:][k] > 10.5:
    #                     coormat[Q[i][j],Q[i][j+1],:][k] = coormat[Q[i][j],Q[i][j+1],:][k] - (bxl/2)

                
    #     coormat = np.concatenate((a,coormat),axis=0)
        
    # file.close()
    
    
    

    # # print(str(coormat[:,0,0][3]))        
    # with open(job +".gjf", "a") as file:
    #     frn = 0
    #     while frn < len(frames)-1:
    #         if frn != 0:
    #             file.write('\n')
    #             file.write('%s\n' % ('--Link1--'))
    #         file.write('%s\n' % ('%NProcShared=12'))
    #         file.write('%s\n' % ('%Mem=12GB'))
    #         file.write('%s\n' % ('# opt=(ReadOPt,MaxStep=10) freq b3lyp/6-311++g(d,p)'))
    #         file.write('\n')
    #         file.write('%s %s\t %s\t %s %s\n' % (" Job=",job, "Partial Optimization", "Step number=", frames[frn]))
    #         file.write('\n')
    #         file.write('%s\n' % ('0 1')) #Change the zero if there is a charge in the molecule
            
    #         for atn in range(0,len(at)):
    #             file.write('%s %s %s %s\n' % (coormat[:,frn,atn][0],coormat[:,frn,atn][1],coormat[:,frn,atn][2],coormat[:,frn,atn][3]))
    #             #file.write('%s %s %s %s\n' % (coormat[:,frn,atn][0],str(coormat[:,frn,atn][1]).format(":.4f"),str(coormat[:,frn,atn][2]).format(":.4f"),str(coormat[:,frn,atn][3]).format(":.4f")))
            
    #         file.write('\n')
    #         file.write('%s %s %s\n' % ('noatoms',"atoms= ", Hpos))
            
    #         frn += 1


    # file.close()        
                     

    
    

if __name__ == "__main__":
    main()
