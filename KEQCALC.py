Box_Sidelength = 2.1 

N_count = 6
O_count = 2



O_Bonded = 1



O_NonBonded = O_count - O_Bonded

N_NonBonded = N_count - O_Bonded


vol = (Box_Sidelength ** 3) * 1E-24
def calcConcentration(noAtoms,vol):
    return (noAtoms / 6.022E23)/ vol

    
print(calcConcentration(O_Bonded,vol)/(calcConcentration(N_NonBonded, vol) * calcConcentration(O_NonBonded, vol)))