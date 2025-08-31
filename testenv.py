
##__init__

import numpy as np
import matplotlib.pyplot as plt
import xlrd
import os
import os.path

plt.rcParams['savefig.dpi'] = 100

import pymcr
from pymcr.mcr import McrAR
from pymcr.regressors import OLS, NNLS
from pymcr.constraints import ConstraintNonneg, ConstraintNorm

from sklearn.linear_model import Ridge

mcrar = McrAR(max_iter=100)

def main():

    start = 203
    data_folder = os.path.join("ONCALPLT")
    
    #file_input = "inputspectra.xls"
    file_input = "PCHEM Lab #2 pKa of Methyl Red.xls"
        
    
    data_file = os.path.join(data_folder, file_input)
    
    ## Reading Excel Doc
    wb = xlrd.open_workbook(data_file)
    sheet = wb.sheet_by_index(3)
    P_Acid = wb.sheet_by_index(1)
    P_Base = wb.sheet_by_index(2)
    wn = np.array((sheet.col_values(0,start)))
    
    
    ## Plot Pure Acid and Base Spectra
    YA = np.array(P_Acid.col_values(1,start))
    YB = np.array(P_Base.col_values(1,start))
    
    PC_Spec = np.stack((YA,YB),axis=0)
    
    plt.plot(wn,YA)
    plt.plot(wn,YB)
    plt.show()
    
    
    ## Making a matrix out of excel data
    sp_list = []
    #print(sheet.ncols)
    for spectrum in range(1,sheet.ncols):
    #for spectrum in range(3,5):
        sp_list.append(np.array(sheet.col_values(spectrum, start)).T)
    
    for i in sp_list:
        plt.plot(wn,i)
    
    plt.show()
        
    d = np.stack((sp_list),axis=0)
    
    
    ## Getting the places to center the Gaussian Peaks
    d_peaks = np.amax(d,axis = 1)
    peak1_intensity = np.amax(d_peaks) 
    peak2_intensity = np.amin(d_peaks)
    
    Row_count = 0
    peak_Dict = {}
    for row in d:
        peak_int = np.amax(row)
        peak_Dict.update({peak_int : Row_count})
        Row_count += 1
    
    r1 = peak_Dict[peak1_intensity]
    r2 = peak_Dict[peak2_intensity]   
    Poor_Guess_P1 = getCenterPeak(wn,d[r1,:]) 
    Poor_Guess_P2 = getCenterPeak(wn, d[r2,:])
    
    
        
    ## Initial Spectra Guess (Poor Guess)
    sp1 = genGaussian(wn, Poor_Guess_P1,75, peak1_intensity)
    sp2 = genGaussian(wn, Poor_Guess_P2,75, peak2_intensity)
                 
    plt.plot(wn, sp1)
    plt.plot(wn, sp2)
    plt.show()
    
    spec_guess = np.stack((sp1,sp2),axis=0)

    ##Regression
    #mcrar.fit(d,ST=PC_Spec)
    mcrar.fit(d,ST=spec_guess)
    # a = mcrar.C_opt_.T
    print(mcrar.C_opt_.T)
    ratio_array = np.log(mcrar.C_opt_.T[0,:]/mcrar.C_opt_.T[1,:])
    print(ratio_array)
    # print(a.shape)
    
    
    #for i in a:
    #    plt.plot(wn,i)
    plt.plot(wn, mcrar.ST_opt_.T)
    plt.xlabel(r'Wavenumber (cm$^{-1}$)')
    plt.ylabel('Intensity (au)')
    plt.title('MCR-AR Retrieved')
    plt.show()
    print('\nFinal MSE: {:.7e}'.format(mcrar.err[-1]))
def getCenterPeak(x,y):
    return  x[y.argmax()]

def genGaussian(dom,center,breadth,mult):
    return np.exp(-(dom-center)**2/(2*breadth**2))*mult


if __name__ == "__main__":
    main()

