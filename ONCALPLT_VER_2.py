import os
import os.path
import matplotlib.pyplot as plt
import time as ti
import numpy as np
import shutil
from os.path import exists


'''
This code cannot handle the Keq for anything more than two oxygens at the moment

'''


def main():
    # Collect data from file into one large list
    starttime = ti.time()
    data_folder = os.path.join("ONCALPLT")

    #file_input = "100ns_100fs.xvg"
    #file_input = "coord_PyAc_sol.xvg"
    file_input = "pa_debug_TA.xvg"

    data_file = os.path.join(data_folder, file_input)
    coordlist = open(data_file).read().split()
    # print(coordlist) #Previous step worked
    FT = float(input(
        "How much time passes between frames? If the number on the PRD file is 0, input 1. "))
    index_pos_list = [i for i in range(
        len(coordlist)) if coordlist[i] == 'legend']
    #print("legend is found at the following index positions:",index_pos_list)
    spgeo = index_pos_list[-1] + 4
    del coordlist[:spgeo]
    sidlen = float(input("What is the sidelength of the box? "))
    vol = (sidlen ** 3) * 1E-24
    cp1 = ti.time()
    #print("Elapsed time for Data condense is ", (ti.time() - starttime)*1000,"ms")

    dimcond = 0.35
    a = (len(index_pos_list) - 5)//3
    run = (3*a)+1

    N_Count = int(input("How many nitrogens are there? "))
    sp = 1

    dimcond = 0.35

    # Defines the starting position for the first X of each atom in the system that we have collected
    N_Sartlist = []
    O_Sartlist = []
    for i in range(0, N_Count):
        N_Sartlist.append(sp + 3*i)
    for i in range(N_Count, a):
        O_Sartlist.append(sp + 3*i)
    #print(N_Sartlist, O_Sartlist)

    # Find out how many time steps there are
    t = []
    for j in range(0, len(coordlist), run):
        t.append(float(coordlist[j]))

    cp2 = ti.time()
    #print("Elapsed time Locating Atoms is ", (cp1 - starttime)*1000,"ms. Total time so far is ", ti.time() - starttime, "seconds")

    # Generate a giant mathematical object for the oxygens
    '''
    Generating an object where number of frames by x oxygen atom x vector for xyz
    then fill it with data from big list of all things
    '''


    O_Pos = []
    for i in O_Sartlist:
        X = Extract(i, coordlist, run)
        O_Pos.append(X)
    O_Pos = np.asarray(O_Pos)

    # print(O_Pos)
    # print(O_Pos)
    
    # Generate a giant mathematical object for the Nitrogens
    '''
    Same as before but this time we have to add three more dimensions to the object with the periodic boundary conditions
    '''


    N_Base = []
    for i in N_Sartlist:
        X = Extract(i, coordlist, run)
        N_Base.append(X)
    N_Base = np.asarray(N_Base)
    # print(N_Base)
    # print(N_Base.shape)

    # #Generate NxTSx3x3x3x3 object for periodic boundary condition
    N_temp = []
    for i in range(3):
        dp = np.transpose(N_Base[:, :, i]) + sidlen
        N_temp.append(dp)
        dn = np.transpose(N_Base[:, :, i])
        N_temp.append(dn)
        dm = np.transpose(N_Base[:, :, i]) - sidlen
        #pbx = np.concatenate((dp,dn,dm)).reshape(3,*dp.shape)
        N_temp.append(dm)
        # print(pbx.shape)
    # print(N_temp)
    #for i in N_temp:
    #    i = np.array(i)

    PBC = [[0, 0, 0], [1, 0, 0], [-1, 0, 0],
           [0, 0, 1], [1, 0, 1], [-1, 0, 1],
           [0, 0, -1], [1, 0, -1], [-1, 0, -1],
           [0, 1, 0], [1, 1, 0], [-1, 1, 0],
           [0, 1, 1], [1, 1, 1], [-1, 1, 1],
           [0, 1, -1], [1, 1, -1], [-1, 1, -1],
           [0, -1, 0], [1, -1, 0], [-1, -1, 0],
           [0, -1, 1], [1, -1, 1], [-1, -1, 1],
           [0, -1, -1], [1, -1, -1], [-1, -1, -1]]

    N_Pos = []
    for c in PBC:
        for i in range(1):
            if c[i] == 0 and c[i+1] == 0 and c[i+2] == 0:  # 1
                N_Pos.append(np.stack((N_temp[1], N_temp[4], N_temp[7])))

            elif c[i] == 1 and c[i+1] == 0 and c[i+2] == 0:  # 2
                N_Pos.append(np.stack((N_temp[0], N_temp[4], N_temp[7])))

            elif c[i] == -1 and c[i+1] == 0 and c[i+2] == 0:  # 3
                N_Pos.append(np.stack((N_temp[2], N_temp[4], N_temp[7])))

            elif c[i] == 0 and c[i+1] == 0 and c[i+2] == 1:  # 4
                N_Pos.append(np.stack((N_temp[1], N_temp[4], N_temp[6])))

            elif c[i] == 1 and c[i+1] == 0 and c[i+2] == 1:  # 5
                N_Pos.append(np.stack((N_temp[0], N_temp[4], N_temp[6])))

            elif c[i] == -1 and c[i+1] == 0 and c[i+2] == 1:  # 6
                N_Pos.append(np.stack((N_temp[2], N_temp[4], N_temp[6])))

            elif c[i] == 0 and c[i+1] == 0 and c[i+2] == -1:  # 7
                N_Pos.append(np.stack((N_temp[1], N_temp[4], N_temp[8])))

            elif c[i] == 1 and c[i+1] == 0 and c[i+2] == -1:  # 8
                N_Pos.append(np.stack((N_temp[0], N_temp[4], N_temp[8])))

            elif c[i] == -1 and c[i+1] == 0 and c[i+2] == -1:  # 9
                N_Pos.append(np.stack((N_temp[2], N_temp[4], N_temp[8])))

            elif c[i] == 0 and c[i+1] == 1 and c[i+2] == 0:  # 10
                N_Pos.append(np.stack((N_temp[1], N_temp[3], N_temp[7])))

            elif c[i] == 1 and c[i+1] == 1 and c[i+2] == 0:  # 11
                N_Pos.append(np.stack((N_temp[0], N_temp[3], N_temp[7])))

            elif c[i] == -1 and c[i+1] == 1 and c[i+2] == 0:  # 12
                N_Pos.append(np.stack((N_temp[2], N_temp[3], N_temp[7])))

            elif c[i] == 0 and c[i+1] == 1 and c[i+2] == 1:  # 13
                N_Pos.append(np.stack((N_temp[1], N_temp[3], N_temp[6])))

            elif c[i] == 1 and c[i+1] == 1 and c[i+2] == 1:  # 14
                N_Pos.append(np.stack((N_temp[0], N_temp[3], N_temp[6])))

            elif c[i] == -1 and c[i+1] == 1 and c[i+2] == 1:  # 15
                N_Pos.append(np.stack((N_temp[2], N_temp[3], N_temp[6])))

            elif c[i] == 0 and c[i+1] == 1 and c[i+2] == -1:  # 16
                N_Pos.append(np.stack((N_temp[1], N_temp[3], N_temp[8])))

            elif c[i] == 1 and c[i+1] == 1 and c[i+2] == -1:  # 17
                N_Pos.append(np.stack((N_temp[0], N_temp[3], N_temp[8])))

            elif c[i] == -1 and c[i+1] == 1 and c[i+2] == -1:  # 18
                N_Pos.append(np.stack((N_temp[2], N_temp[3], N_temp[8])))

            elif c[i] == 0 and c[i+1] == -1 and c[i+2] == 0:  # 19
                N_Pos.append(np.stack((N_temp[1], N_temp[5], N_temp[7])))

            elif c[i] == 1 and c[i+1] == -1 and c[i+2] == 0:  # 20
                N_Pos.append(np.stack((N_temp[0], N_temp[5], N_temp[7])))

            elif c[i] == -1 and c[i+1] == -1 and c[i+2] == 0:  # 21
                N_Pos.append(np.stack((N_temp[2], N_temp[5], N_temp[7])))

            elif c[i] == 0 and c[i+1] == -1 and c[i+2] == 1:  # 22
                N_Pos.append(np.stack((N_temp[1], N_temp[5], N_temp[6])))

            elif c[i] == 1 and c[i+1] == -1 and c[i+2] == 1:  # 23
                N_Pos.append(np.stack((N_temp[0], N_temp[5], N_temp[6])))

            elif c[i] == -1 and c[i+1] == -1 and c[i+2] == 1:  # 24
                N_Pos.append(np.stack((N_temp[2], N_temp[5], N_temp[6])))

            elif c[i] == 0 and c[i+1] == -1 and c[i+2] == -1:  # 25
                N_Pos.append(np.stack((N_temp[1], N_temp[5], N_temp[8])))

            elif c[i] == 1 and c[i+1] == -1 and c[i+2] == -1:  # 26
                N_Pos.append(np.stack((N_temp[0], N_temp[5], N_temp[8])))

            elif c[i] == -1 and c[i+1] == -1 and c[i+2] == -1:  # 27
                N_Pos.append(np.stack((N_temp[2], N_temp[5], N_temp[8])))

    for i in N_Pos:
        i = np.array(i)
        # print(i.shape)

    for i in range(0, len(N_Pos), 3):
        N_Pos[i] = np.stack((N_Pos[i], N_Pos[i+1], N_Pos[i+2]), axis=0)
    for i in range(0, len(N_Pos), 9):
        N_Pos[i] = np.stack((N_Pos[i], N_Pos[i+3], N_Pos[i+6]), axis=1)
    for i in range(0, len(N_Pos), 27):
        N_Pos[i] = np.stack((N_Pos[i], N_Pos[i+9], N_Pos[i+18]), axis=2)
    N_Pos = N_Pos[0:1]
    N_Pos = N_Pos[0]
    # print(N_Pos[0,0,0,:,:,0].shape)
    # print(np.transpose(O_Pos[0,:,:]).shape)

    # Initialize distance matrix
    dist_Obj = np.zeros((len(t), len(O_Sartlist), len(N_Sartlist), 3, 3, 3))
    #dist_Obj = np.zeros((3,3,3,len(O_Sartlist),len(t),len(N_Sartlist)))
    # print(dist_Obj.shape)

    # Distance Formula applied to Tensor Object

    for i in range(0, len(O_Sartlist)):
        for j in range(0, len(N_Sartlist)):
            for k in range(3):
                for l in range(3):
                    for m in range(3):
                        #dist_Obj[:,i,j,k,l,m] = math.sqrt(sum(pow((N_Pos[k,l,m,:,:,j] - np.transpose(O_Pos[i,:,:])),2)))
                        #dist_Obj[:,i,j,k,l,m] = N_Pos[k,l,m,:,:,j] - np.transpose(O_Pos[i,:,:])
                        dist_Obj[:, i, j, k, l, m] = pow(
                            sum(pow(N_Pos[k, l, m, :, :, j] - np.transpose(O_Pos[i, :, :]), 2)), 0.5)

    print(dist_Obj.shape)
    minDist = np.amin(dist_Obj, axis=(2, 3, 4, 5))
    minindax2 = np.argmin(dist_Obj, axis=2)
    minindax3 = np.argmin(dist_Obj, axis=3)
    minindax4 = np.argmin(dist_Obj, axis=4)
    minindax5 = np.argmin(dist_Obj, axis=5)
    
    # for i in minindax2,minindax3,minindax4,minindax5:
    #     print(i)
    
    

    tarr = np.array(t)

    stackli = []
    stackli.append(tarr)
    for n in range(0, len(O_Sartlist)):
        stackli.append(np.array(minDist[:, n]))

    mindistvtime = np.stack((stackli), axis=1)
    # print(mindistvtime)

    num_dim = []
    num_nondim = []
    PyrMono_Conc = []
    AcetMono_Conc = []
    num_pyr = []
    num_acet = []
    keq = []

    #print(minDist[:, 0])
    for i in range(0, len(t)):
        a = minDist[i, :]
        dimercount = 0

        Check = np.all(a < dimcond, axis=0)
        if Check.all() == True:
            dimercount += np.size(Check)
        elif Check.all() == False:
            dimercount += (np.count_nonzero(Check))
            
            
        # for j in range(0,len(a),2):
        #     if a[j] <= dimcond or a[j+1] <= dimcond:
        #         dimercount += 1
        #     elif a[j] <= dimcond and a[j+1] <= dimcond:
        #         dimercount += 2

            # print("I did something")\

        O_NonBonded = len(O_Pos) - dimercount
        N_NonBonded = N_Count - dimercount
        moncount = O_NonBonded + N_NonBonded
        num_acet.append(O_NonBonded)
        num_pyr.append(N_NonBonded)
        PyrMono_Conc.append(calcConcentration(N_NonBonded, vol))
        AcetMono_Conc.append(calcConcentration(O_NonBonded, vol))
        num_nondim.append(moncount)
        num_dim.append(dimercount)
        #keq.append(calcConcentration(dimercount, vol) /
                   #(calcConcentration(N_NonBonded, vol) * calcConcentration(O_NonBonded, vol)))

    # print(keq)
    plt.plot(t, num_dim, label="Number of dimers")
    plt.plot(t, num_acet, label="Number of Acetic Acid Monomers")
    plt.plot(t, num_pyr, label="Number of Pyridine Monomers")
    #plt.plot(t,num_nondim, label = "number of monomers")
    plt.xlabel("Timestep in picoseconds")
    plt.legend()
    #plt.ylabel("Number of Dimer")
    plt.show()

    # plt.plot(t,AcetMono_Conc, label = "Concentration of Acetic Acid Monomers")
    # plt.xlabel("Timestep in picoseconds")
    # plt.legend()
    # plt.ylabel("Molar Concentration")
    # plt.show()

    # plt.plot(t,PyrMono_Conc, label = "Concentration of Pyridine Monomers")
    # plt.xlabel("Timestep in picoseconds")
    # plt.legend()
    # plt.ylabel("Molar Concentration")
    # plt.show()

    # plt.plot(t,keq)
    # plt.xlabel("Timestep in picoseconds")
    # plt.ylabel("Keq")
    # plt.show()

    ED = 0
    ND = 0
    AD = 0
    for i in num_dim:
        if i == len(O_Pos):
            ED += 1
        elif i == 0:
            ND += 1
        elif i != len(O_Pos) and i != 0:
            AD += 1

    print("% of total simulation where every oxygen participates in a dimer",
          (ED/len(num_dim))*100, "%")
    print("% of total simulation where everything is a monomer",
          (ND/len(num_dim))*100, "%")
    print("% of total simulation where there is one dimer",
          (AD/len(num_dim))*100, "%")
    #print("Average Keq", sum(keq)/len(keq))

    # print(minDist)

    
    for i in range(0, len(O_Sartlist)):
        y = minDist[:, i]

        # print(len(y))
        x = t
        plt.plot(x, y, color = "b")
        
    fig, axs = plt.subplots(2, 2,sharey=True)
    #fig.suptitle("O-N Distance")
    #fig.legend()
    axs[0, 0].plot(t, minDist[:,0],color="b")
    axs[0, 0].axhline(0.35,color = "r", linestyle = "--")
    axs[0,0].set_xlim([0,5000])
    #axs[0, 0].xlim([0,5000])
    axs[0, 0].set_xlabel("Timestep in picoseconds",fontweight = "bold")
    axs[0, 0].set_ylabel("O-N Distance (nm)",fontweight = "bold")
    
    
    axs[0, 1].plot(t, minDist[:,0],color="b")
    axs[0, 1].axhline(0.35,color = "r", linestyle = "--")
    axs[0, 1].set_xlim([500,560])
    axs[0, 1].set_xlabel("Timestep in picoseconds",fontweight = "bold")
    #axs[0, 1].ylabel("O-N Distance in nm")
    
    axs[1, 0].plot(t, minDist[:,0],color="b")
    axs[1, 0].axhline(0.35,color = "r", linestyle = "--")
    axs[1, 0].set_xlim([1550,1650])
    axs[1, 0].set_xlabel("Timestep in picoseconds",fontweight = "bold")
    axs[1, 0].set_ylabel("O-N Distance (nm)",fontweight = "bold")
    
    axs[1, 1].plot(t, minDist[:,0],color="b")
    axs[1, 1].axhline(0.35,color = "r", linestyle = "--")
    axs[1, 1].set_xlim([3500,3700])
    axs[1, 1].set_xlabel("Timestep in picoseconds",fontweight = "bold")
    #axs[1, 1].ylabel("O-N Distance in nm")
   # plt.ylim(top = 0.35)
    # plt.axhline(0.35,color = "r", linestyle = "--")
    # plt.xlim([0,5000])
    # plt.xlabel("Timestep in picoseconds")
    # plt.ylabel("O-N Distance in nm")
    #plt.grid()
    fig.show()

    # Dimlife = []
    # t  # st = [0.35, 0.35, 0.2, 0.37, 0.367, 0.354, 0.348,0.35, 0.337, 0.344, 0.349, 0.339, 0.414]

    # for i in range(0, len(O_Sartlist)):
    #     y = minDist[:, i]
    #     count = 0
    #     for j in y:
    #         if j <= 0.35:
    #             count += 1
    #         else:
    #             Dimlife.append(count)
    #             count = 0

    # Dimlife = [k for k in Dimlife if k != 0]
    # Dimlife = [k * FT for k in Dimlife]
    # avg = round(sum(Dimlife)/len(Dimlife))
    # avgstring = "Average lifespan of the dimer in femtoseconds is " + str(avg)

    # plt.hist(Dimlife, color="purple")
    # plt.xlabel("Lifespan of dimer in Femtoseconds")
    # plt.ylabel("Frequency of lifespan")
    # plt.show()
    # print(avgstring)
    
    #print(np.all(mindistvtime < 0.35, axis=0))

    Frame_Selection(mindistvtime, dimcond, data_folder, t)

    

def Frame_Selection(itr, dimcond, o, t):

    divcond = 50

    with open("frames.dat", "w") as frames_out:
        
        randomtimeparam = False
        dimercondparam = False
        
        
        for i in range(0, len(t)):
            
            if np.any(itr[i,:] < dimcond) == True:
                if itr[i,0] < dimcond:
                    temp = np.all(itr < dimcond, axis=0)
                    temp2 = np.count_nonzero(temp)
                    if temp2 < 2:
                        dimercondparam = False
                    else:
                        dimercondparam = True
                else:    
                    dimercondparam =  True
            if itr[i,0] % divcond == 0:
                randomtimeparam = True
            
            
            if randomtimeparam == True and dimercondparam == True:
                frames_out.write(str(itr[i, 0]))
                frames_out.write("\n")
                
            randomtimeparam = False
            dimercondparam = False
    frames_out.close()


    datfile = "frames.dat"
    file_exists = False
    file_exists = os.path.exists(os.path.join(o, datfile))
    if file_exists == True:
        os.remove(os.path.join(o, datfile))
    shutil.move(datfile, o)


def Extract(sp, coordlist, run):
    Mat1 = []
    for j in range(sp, len(coordlist), run):
        Vect1 = np.array([float(coordlist[j]), float(
            coordlist[j+1]), float(coordlist[j+2])])
        Mat1.append(Vect1)
    return Mat1


def calcConcentration(noAtoms, vol):
    return (noAtoms / 6.022E23) / vol


if __name__ == "__main__":
    main()
