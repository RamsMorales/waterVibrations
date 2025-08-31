import os
import os.path
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

def main():
    
        Dat_dir = os.path.join("ONCALPLT")

        # Energy_input = "0.5_5_DEBUG_energy_prd.xvg" 
        Temp_input = "temptest.xvg"
        # TotEn_input = "0.5_5_DEBUG_TOTEN_prd.xvg"
        
        #Plot(Energy_input,Dat_dir,"Kinetic energy (Kj/mol)","orange")
        Plot(Temp_input, Dat_dir,"Temperature (K)","slategray",5000.000000,"Test","Raw Data")
        #Plot(TotEn_input,Dat_dir,"Total energy (Kj/mol)","orange")
        
        # Energy_input = "0.5_5_DEBUG_energy_eql.xvg" 
        #Temp_input = "pa_50ns2_prdT.xvg"
        # TotEn_input = "0.5_5_DEBUG_TOTEN_eql.xvg"
        
        #Plot(Energy_input,Dat_dir,"Kinetic energy (Kj/mol)")
        #Plot(Temp_input, Dat_dir,"Temperature (K)","green",5000.000000,"Test")
        #Plot(TotEn_input,Dat_dir,"Total energy (Kj/mol)")
        
        #Plot(Energy_input,Dat_dir,"Kinetic energy (Kj/mol)","green")
        #Plot(Temp_input, Dat_dir,"Temperature (K)","green")
        #Plot(TotEn_input,Dat_dir,"Total energy (Kj/mol)","green")

def Plot(file_input,data_folder,Y_Units,cvar,ns,Job,label):
    
    model = LinearRegression()
    data_file = os.path.join(data_folder, file_input)


    count = 0
    with open(data_file, "r") as f:
        for line in f:
            if line.startswith("#") == True or line.startswith("@") == True:
                count += 1
    f.close
    
    
    Dat = np.genfromtxt(data_file,skip_header=count)
    #print(TempDat[:,0])
    plt.plot(Dat[:,0],Dat[:,1],color=cvar,label=label)
    # plt.plot(Dat[:,0],Dat[:,1],color="blue")
    plt.xlabel("Timestep number",fontweight="bold",fontsize="10")
    plt.ylabel(Y_Units,fontweight="bold",fontsize="10")
    
    
    slc = np.where(Dat[:,0] == ns)
    #print(slc[0])
    X = Dat[0:slc[0][0]+1,0].reshape(-1,1)
    Y = Dat[0:slc[0][0]+1,1]
    
    model.fit(X,Y)
    print(Job,"slope:",model.coef_*1000,"K/ns")
    #plt.axhline(Dat[0,1],slope=model.coef_,color="r",label="Current change in temperature over time")
    x2=Dat[:,0]
    #print(Dat[0,1])
    y2=(model.coef_ * x2) + model.intercept_
    y3 = 0 * x2 + model.intercept_
    plt.plot(x2,y2,color="r",linestyle="--",label="Current change in temperature over time")
    plt.plot(x2,y3,color="b",linestyle="--",label="Expected change in temperature over time")
    plt.legend()
    
    #scalex=True,
    plt.show()
                
        
if __name__ == "__main__":
    main()
        