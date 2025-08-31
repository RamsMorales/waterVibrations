import os
import shutil
import os.path
import numpy as np
import math
import matplotlib.pyplot as plt

i_0 = -0.92 #changes the a on the interval [a,b]  
f = 3.72   #change the  b on the interval [a,b]
steps = 117    #amount of steps 

       
c = np.linspace(i_0,f,steps)
for i in c:
    if i < 1e-7:
        i = 0


print(c)
if 0 in c:
    print("\n")

    print('interval contains zero')
else:
    print("\n")
    print('change step value or range')

data_folder = os.path.join("geometryB")
file_input = "2997_92_204.log" #This is for step 3
data_file = os.path.join(data_folder, "pyridine_acetic_OPT_FREQ.log")




def main():

    choice = 0
    while choice != "Exit":
        display_menu()
        choice = input("What step of the program do you want to run? ")
        if choice == "1":
            a = int(input("How many atoms are there in the molecule? "))
            Data_Mine(a)
            break
        elif choice == "2":
            a = int(input("How many atoms are there in the molecule? "))
            Input_gen(a)
            break
        elif choice == "3":
            a = int(input("How many atoms are there in the molecule? "))
            AVF_calc(a)
            break
        elif choice == "4":
            print("Exiting the program")
            break
        else:
            print("Invalid option")
            break
            
        
def display_menu():
    print("Menu")
    print("----------------------------------------------------------------------------")
    print("Step 1 to get data from initial file")
    print("Step 2 to generate input for Single Point Energy calculation")
    print("Step 3 to get Anharmonic Vibrational Frequency and Transition Dipole Probability")
    print("Exit")
    
def Data_Mine(a):
    #Opening the file and taking out all of the string data
    '''
    The first lines of code are the global variables. They only need to be changed 
    once when you switch from machine to machine so you have everything in the right folder.
    '''

    print("Remember to update your data file.")
    
    pythout = "/Users/ramsonmunoz/Desktop/BVanHooz_Research/Python_programs" #This will need changing when shifting machines
    teststart = "/Users/ramsonmunoz/Desktop/BVanHooz_Research/Python_programs/testfile.txt"
    testend = "/Users/ramsonmunoz/Desktop/BVanHooz_Research/Python_programs/geometryB/testfile.txt"
    atomdict = {1 : "H",2 : "He",3 : "Li",4 : "Be",5 : "B",6 : "C",7 : "N",8 : "O",9 : "F",
            10 : "Ne",11 : "Na",12 : "Mg",13 : "Al",14 : "Si",15 : "P",16 : "S",17 : "Cl",
            18 : "Ar",19 : "K",20 : "Ca",21 : "Sc",22 : "Ti",23 : "V",24 : "Cr",25 : "Mn",
            26 : "Fe",27 : "Co",28 : "Ni",29 : "Cu",30 : "Zn",31 : "Ga",32 : "Ge",33 : "As",
            34 : "Se",35 : "Br",36 : "Kr",37 : "Rb",38 : "Sr",39 : "Y",40 : "Zr",41 : "Nb",
            42 : "Mo",43 : "Tc",44 : "Ru",45 : "Rh",46 : "Pd",47 : "Ag",48 : "Cd",49 : "In",
            50 : "Sn",51 : "Sb",52 : "Te",53 : "I",54 : "Xe",55 : "Cs",56 : "Ba",57 : "La",
            58 : "Ce",59 : "Pr",60 : "Nd",61 : "Pm",62 : "Sm",63 : "Eu",64 : "Gd",65 : "Tb",
            66 : "Dy",67 : "Ho",68 : "Er",69 : "Tm",70 : "Yb",71 : "Lu",72 : "Hf",73 : "Ta",
            74 : "W",75 : "Re",76 : "Os",77 : "Ir",78 : "Pt",79 : "Au",80 : "Hg",81 : "Ti",
            82 : "Pb",83 : "Bi",84 : "Po",85 : "At",86 : "Rn",87 : "Fr",88 : "Ra",89 : "Ac",
            90 : "Th",91 : "Pa",92 : "U",93 : "Np",94 : "Pu",95 : "Am",96 : "Cm",97 : "Bk",
            98 : "Cf",99 : "Es",100 : "Fm",101 : "Md",102 : "No",103 : "Lr",104 : "Rf",
            105 : "Db",106 : "Sg",107 : "Bh",108 : "Ha",109 : "Mt",110 : "Ds",111 : "Rg",
            112 : "Cn",113 : "Nh",114 : "F",115 : "Mc",116 : "Lv",117 : "Ts",118 : "Og"}


    wordlist = []
    with open(data_file, "r") as file:
        for line in file:
            #print(line)
            for word in line.split():
                wordlist.append(word)
        
        
    
    #Setting up a reference sheet that is a little more intuitive
    with open("testfile.txt", "w") as file:
        for i in range(0,len(wordlist)):
            n = wordlist[i]
            file.write('%s\n' % (n))
    shutil.move(teststart, testend) 
          
    search_term = input("Input the vibration that you are calculating: ")
    #column = input('which column is the vibration in? Type 1 2 or 3: ')

    index_pos = wordlist.index(search_term)
    column = index_pos - 8
    if column % 3 == 2:
        run = 34
    elif column % 3 == 1:
        run = 36
    elif column % 3 == 0:
        run = 38
    iterations = a
    index_pos_list = [ i for i in range(len(wordlist)) if wordlist[i] == 'Standard' ]
    #print(index_pos_list)
    #print("Standard is found at the following index positions:",index_pos_list)
    spgeo = index_pos_list[-2]
    sp = int(spgeo) + 16
    temp_start_vib = index_pos
    pdx = temp_start_vib + run 
    px = sp + 2
    py = sp+ 3
    pz = sp + 4
    pdy = pdx + 1
    pdz = pdx+ 2
    step_loc = 11 # this number will change based on the number of atoms
    #Removing old files        
    os.remove(data_folder + "/n.txt")
    os.remove(data_folder + "/x.txt")
    os.remove(data_folder + "/y.txt")
    os.remove(data_folder + "/z.txt")
    os.remove(data_folder + "/dx.txt")
    os.remove(data_folder + "/dy.txt")
    os.remove(data_folder + "/dz.txt")
    #Pulling the x y z values from the Gaussian output file
    #Here we are writing a bunch of new files like the old code. Each file will 
    #contain the corresponding data bin.            
    with open("n.txt", "w") as file:
        for i in range(0,iterations):
            n = int(wordlist[sp+6*i])
            a = atomdict[n]
            file.write('%s\n' % (a))     
    os.rename(pythout + '/n.txt', data_folder +'/n.txt')
    
    with open("x.txt", "w") as file:    
        for i in range(0,iterations):
            n = wordlist[px+6*i]
            file.write('%s\n' % (n))     
    os.rename(pythout + '/x.txt', data_folder +'/x.txt')
        
    with open("y.txt", "w") as file:
        for i in range(0,iterations):
            n = wordlist[py+6*i]
            file.write('%s\n' % (n))     
    os.rename(pythout + '/y.txt', data_folder +'/y.txt')
        
    with open("z.txt", "w") as file:
        for i in range(0,iterations):
            n = wordlist[pz+6*i]
            file.write('%s\n' % (n))     
    os.rename(pythout + '/z.txt', data_folder +'/z.txt')
      
    #pulling the vibration data
    with open("dx.txt", "w") as file:    
        for i in range(0,iterations):
            n = wordlist[pdx+step_loc*i]
            file.write('%s\n' % (n))     
    os.rename(pythout + '/dx.txt', data_folder +'/dx.txt')
       
    with open("dy.txt", "w") as file:
        for i in range(0,iterations):
            n = wordlist[pdy+step_loc*i]
            file.write('%s\n' % (n))     
    os.rename(pythout + '/dy.txt', data_folder +'/dy.txt')
        
    with open("dz.txt", "w") as file:
        for i in range(0,iterations):
            n = wordlist[pdz+step_loc*i]
            file.write('%s\n' % (n))     
    os.rename(pythout + '/dz.txt', data_folder +'/dz.txt')
        
def Input_gen(a):

    #Collecting The input data
    data_file = os.path.join(data_folder, "n.txt")
    nlist = lines_list = open(data_file).read().splitlines()
    print(nlist)


    data_file = os.path.join(data_folder, "x.txt")
    xlist = lines_list = open(data_file).read().splitlines()
    print(xlist)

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




    job = str(input("What job are you doing? "))
    #Generating the file
    with open(job +".gjf", "w") as f2:
        for j in range (0,steps):
            if j != 0:
                f2.write('\n')
                f2.write('%s\n' % ('--Link1--'))
            f2.write('%s\n' % ('%NProcShared=22'))
            f2.write('%s\n' % ('%Mem=22GB'))
#            f2.write('%s\n' % ('%Chk=scan')) 
#            f2.write('%s\n' % ('#n B3LYP/6-311++G(d,p)'))
#            f2.write('%s\n' % ('#n B3LYP/6-311++G(d,p) EmpiricalDispersion=GD3 SCRF=(Solvent=Acetonitrile)'))
            f2.write('%s\n' % ('#n B3LYP/6-311++G(d,p) EmpiricalDispersion=GD3'))
#            f2.write('%s\n' % ('#n B3LYP/6-31G(d) EmpiricalDispersion=GD3 SCRF=(Solvent=Water)'))
#            f2.write('%s\n' % ('#n B3LYP/6-31G(d) EmpiricalDispersion=GD3'))
#            f2.write('%s\n' % ('#n B3LYP/6-311++G(d,p) SCRF=(Solvent=Water)'))
            f2.write('\n')
            f2.write('%s %s\n %s\n %s %s\n' % (" Job=",job, "Calculation= SPE Calculation", "Job number=", j))
            f2.write('\n')
            f2.write('%s\n' % ('0 1')) #Change the zero if there is a charge in the molecule

            for i in range (0,a):
                f2.write('%s %s %s %s\n' % (nlist[i],"{:.9f}".format(float(xlist[i]) + (float(c[j])*float(dxlist[i]))),"{:.9f}".format(float(ylist[i]) + (float(c[j])*float(dylist[i]))),"{:.9f}".format(float(zlist[i]) + (float(c[j])*float(dzlist[i])))))
            f2.write('\n')
            
def AVF_calc(a):
    
    data_file = os.path.join(data_folder, file_input)
    data_list = open(data_file).read().split()
    
    #Pulling the Math data
    
    n_file = os.path.join(data_folder, "n.txt")
    nlist = lines_list = open(n_file).read().splitlines()
    #print(nlist)

    x_file = os.path.join(data_folder, "x.txt")
    xlist = lines_list = open(x_file).read().splitlines()
    #print(xlist)

    y_file = os.path.join(data_folder, "y.txt")
    ylist = lines_list = open(y_file).read().splitlines()
    #print(ylist)

    z_file = os.path.join(data_folder, "z.txt")
    zlist = lines_list = open(z_file).read().splitlines()
    #print(zlist)

    dx_file = os.path.join(data_folder, "dx.txt")
    dxlist = lines_list = open(dx_file).read().splitlines()
    #print(xlist)

    dy_file = os.path.join(data_folder, "dy.txt")
    dylist = lines_list = open(dy_file).read().splitlines()
    #print(ylist)

    dz_file = os.path.join(data_folder, "dz.txt")
    dzlist = lines_list = open(dz_file).read().splitlines()
    #print(zlist)


    #Setting up databins for energy and dipole and pulling the corresponding values and converting them to usable math data. 
    energy = []
    # print(energy)
    xdip = []
    ydip = []
    zdip = []
    for i, line in enumerate(data_list):
        if "E(RB3LYP)" in line: 
            for l in data_list[i+2:i+3]: 
                energy.append((l))
        if "Debye):" in line: 
            for l in data_list[i+2:i+3]: 
                xdip.append((l))
        if "Debye):" in line: 
            for l in data_list[i+4:i+5]: 
                ydip.append((l))
        if "Debye):" in line: 
            for l in data_list[i+6:i+7]: 
                zdip.append((l))
    
    
    elist = list(map(float,energy))        
    energy = list(map(float,energy))
    xdip = list(map(float,xdip))
    ydip = list(map(float,ydip))
    zdip = list(map(float,zdip))
    
    xdip = np.asmatrix(xdip)
    ydip = np.asmatrix(ydip)
    zdip = np.asmatrix(zdip)
    
    #Scaling energy 
    
    scaled_elist = []
    for i in elist:
        scaled_elist.append(i-min(elist))
        
    templist = []
    for i in energy:
        templist.append(i* 219474.63)
    
    
    energyscaled = []
    print(min(templist))
    for i in templist:
        energyscaled.append(i-min(templist))
    #print(energyscaled) 
    import xlwt
    from tempfile import TemporaryFile
    book = xlwt.Workbook()
    sheet1 = book.add_sheet('sheet1')

    #supersecretdata = [34,123,4,1234,12,34,12,41,234,123,4,123,1,45123,5,43,61,3,56]

    for i,e in enumerate(energyscaled):
        sheet1.write(i,1,e)

    name = "random.xls"
    book.save(name)
    book.save(TemporaryFile())      
    #Getting Q
    Q = []
    me = 0.00054
    for j in range (0,steps):
        for i in range (0,a):
            if nlist[i] == 'C':
                nlist[i] = math.sqrt(12.011/me)
            if nlist[i] == 'Cl':
                nlist[i] = math.sqrt(35.453/me)
            if nlist[i] == 'O':
                nlist[i] = math.sqrt(15.999/me)
            if nlist[i] == 'H':
                nlist[i] = math.sqrt(1.008/me)
            if nlist[i] == 'N':
                nlist[i] = math.sqrt(14.007/me)
            l = float(dxlist[i])
            m = float(dylist[i])
            n = float(dzlist[i])
            o = pow(l,2)
            p = pow(m,2)
            q = pow(n,2)
            r = (abs(o) + abs(p) + abs(q))
            s = float(c[j]) * r
            t = s*1.88679245 #in Bohr radii
            Q.append(nlist[i] * t)
    q = []
    for i in range(0, len(Q), a):
        q.append(sum(Q[i:i+a]))
    #Making Potential Energy Operator
    V = []
    for i in range(0,steps):
        for j in range(0,steps):
            if i == j:
                V.append(scaled_elist[i]) #elist[i])
            elif i != j:
                V.append(0)
    #print(V)
    Vmatrix = []
    while V != []:
        Vmatrix.append(V[:steps])
        V = V[steps:]
    #print(Vmatrix)          

    #Making Kinetic Energy Operator
        
    q.sort()   
    T = []
    for i in range(0,steps):
        for j in range(0,steps):
            Qs = q[1]-q[0]
            a1 = 2 * (Qs**2)
            a2 = (-1)**(i-j)
            Tf = a2 * (1/a1)
            if i == j:
                p1 = (math.pi**2)/3
                T.append(p1*Tf)   
            elif i != j:
                p2 = 2/((i-j)**2)
                T.append(p2*Tf)
    #print(T)
    Tmatrix = []
    while T != []:
        Tmatrix.append(T[:steps])
        T = T[steps:]
    #print(Tmatrix)         

    #Hamiltonian 
    atta = np.array(Tmatrix) 
    boy = np.array(Vmatrix) 
    H = np.add(atta, boy)
    #print(H)


    #Finding eigenvalues and eigenvectors
    eigenvalues, eigenvectors = np.linalg.eig(H)
    #print(eigenvalues)
    evalues = []
    for i in eigenvalues:
        evalues.append(i* 219474.63)
    evalues.sort()
    #print("The eigen values are:\n",evalues)
    #print(eigenvectors)
    evalues.sort()
    de = delta_e = evalues[1] - evalues[0]
    #print(eigenvalues[0])
    #print(eigenvalues[1])
    vf = de
    print('The anharmonic vibrational frequency is:', vf)
        
    #Plotting the graph
    x = list(q)
    # print(x)
    #print(x)
    y = list(energyscaled)
    #print(y[0],y[-1])

    fig, ax = plt.subplots()
    ax.plot(x, y)

    ax.set(xlabel='Q', ylabel='V',
       title='')
    ax.grid()
    plt.show()
    
    #Transition dipole probability
    #Pulling 2nd lowest eigenvector. 
    E2 = np.asmatrix(eigenvectors[1])

    #Pulling lowest eigenvector and turing into a column
    E1 = np.asmatrix(eigenvectors[0])
    E1 = np.transpose(E1)

    #Calculating the Transition Dipole Probability
    diagmatx = np.zeros((steps,steps))
    np.fill_diagonal(diagmatx, xdip)
    x = np.matmul(np.matmul(E2,diagmatx),E1)
    diagmaty = np.zeros((steps,steps))
    np.fill_diagonal(diagmaty, ydip)
    y = np.matmul(np.matmul(E2,diagmaty),E1)
    diagmatz = np.zeros((steps,steps))
    np.fill_diagonal(diagmatz, zdip)
    z = np.matmul(np.matmul(E2,diagmatz),E1)

    dipmag = math.sqrt((x**2 + y**2 + z**2))   
    print("The transition dipole probability is", dipmag**2)

main()    