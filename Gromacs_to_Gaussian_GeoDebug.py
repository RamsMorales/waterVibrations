import os
import os.path
import numpy as np
import shutil

data_folder = os.path.join("ONCALPLT") 
file_input = "pa_debug.xvg"
#file_input = "tempfile.txt"
atoms_input = "atoms.dat"

data_file = os.path.join(data_folder, file_input)
atoms_file = os.path.join(data_folder, atoms_input)

dat = np.genfromtxt(data_file)

out_folder = os.path.join("debug_out")

try:
    shutil.rmtree(out_folder)
except OSError:
    print ("Deletion of the directory %s failed" % out_folder)
else:
    print ("Successfully deleted the directory %s" % out_folder)
    

    try:
        os.mkdir(out_folder)
    except OSError:
        print ("Creation of the directory %s failed" % out_folder)
    else:
        print ("Successfully created the directory %s " % out_folder)
    
        # print(Dat)
        
        with open(atoms_file, "r") as af:
            at = []
            for line in af:
                temp = line.split()
                at.append(temp[0])
            
            af.close()
        
        at = np.array(at)
        # print(at.shape)
        
        # print(dat[0,1:4])
        rep =  int(dat.shape[0] / at.shape[0])
        # print(rep)
        k = 0
        l = (at.shape[0] - 1) 
        for i in range(0,rep):
            outfile_name = str(i) + "debug_geo.xyz"
            with open(str(i) + "debug_geo.xyz","a") as f:
                    f.write('%s\n' % (at.shape[0]))
                    f.write('\n')
                    b = 0
                    for j in range(k,l+1):
                        f.write('%s %s %s %s\n' % (at[b],dat[j,1],dat[j,2],dat[j,3]))
                        b += 1
            k += at.shape[0]
            l += at.shape[0]
            f.close()
            
            shutil.move(os.path.join(outfile_name),os.path.join(out_folder,outfile_name))