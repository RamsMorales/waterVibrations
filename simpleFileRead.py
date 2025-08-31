#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jun 24 12:21:48 2024

@author: ramsonmunoz
"""
countError = 0
countJob = 0
countNormal = 0;

with open("PBCFIXED_POPT_PYACET_CCL4_0SOL.log") as file:
    for line in file:
        if("processed by link 9999") in line:
            print(line)
            countError += 1
        if("Job cpu") in line:
            print(line)
            countJob += 1
        if("Normal termination of Gaussian 16") in line:
            print(line)
            countNormal += 1
            
print(str(countError) + " of " + str(countJob))
print(countNormal)
file.close()