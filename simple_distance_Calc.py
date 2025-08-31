import math

def main():

    x2 = float(input("Enter the number value of x2 ")) 
    x1 = float(input("Enter the number value of x1 ")) 
    y2 = float(input("Enter the number value of y2 ")) 
    y1 = float(input("Enter the number value of y1 ")) 
    z2 = 0#float(input("Enter the number value of z2 "))  
    z1 = 0#float(input("Enter the number value of z1 "))

    dist = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(dist, "Angstroms") 

main()