import pubchempy as pcp
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager



def main():  
    
    Error = True
    ## Inputs ##
    
    S = limit_float("Enter the sidelength of your box in nm: ")
    
    
    
    ## Get CID ##
    while Error:
        ST_Name = input("Enter the name of the solvent: ")
        lib = "https://pubchem.ncbi.nlm.nih.gov/compound/" # this may need to be updated should the website change
        try:
            C = pcp.get_compounds(ST_Name, 'name')[0]
            CID = str(C.cid)
        
        ## Constants ##
        
            Av = 6.022e23 
            MMst = float(C.molecular_weight)
        
        #Density#
        
        
            #- Web Scraper -#
            browser = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
            browser.get(lib + CID)
            
            try:
                densec = WebDriverWait(browser, 30).until(
                    EC.presence_of_element_located((By.ID,"Density"))
                    )
                densec2 = densec.find_element(By.CLASS_NAME,"section-content-item")
                densec3 = densec2.find_element(By.TAG_NAME,"p")
                density_text = densec3.text.split()
                
            finally:
                browser.quit()
            
            
            rho = float(density_text[0])
            
            ## Calculator Portion ##
            
            Sconv = S / 1e7
            
            Mst = rho * (Sconv ** 3) #mass in grams
            Ust = MMst/Av
            Npure = Mst//Ust
            print("A box with sidelength",S, "will need", int(Npure), "molecules of", ST_Name, 
                  "to produce a pure cube with density", str(rho) + "g/cm^3")
            Error = False
        except IndexError:
            print("Could not find molecule on PubChem. Either molecule doesn't exist, or there is an error in the input.")
            Error = True
            
        
def limit_float(prompt):
    cuttoff = 10
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Sorry, I didn't understand that.")
            continue

        if value <= 0.7:
            print("Sorry, your response must be greater than 0.7 nm. If you are sure of your box size, change the cutoff")
            continue
        elif value > cuttoff:
            print("Sorry, your box size is larger than supported.", 
                  "If you are sure of you box size, change cutoff.")
            continue
        else:
            break
    return value
    
if __name__ == "__main__" :
    main()